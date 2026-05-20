"""
Media transcription and parsing for the Telegram bot.

Audio  → faster-whisper (small model, local, free)
Images → Florence-2 vision (local, free, MPS-accelerated) + EasyOCR fallback
Docs   → pdfplumber (PDF) / python-docx (DOCX) / plain text
"""

import os
import base64
import logging
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

# ─── Audio ───────────────────────────────────────────────────────────────────

_whisper_model = None

def _get_whisper():
    global _whisper_model
    if _whisper_model is None:
        import whisper
        logger.info("Loading OpenAI Whisper small model...")
        _whisper_model = whisper.load_model("small")
        logger.info("Whisper ready.")
    return _whisper_model


def transcribe_audio(file_path: str) -> str:
    """Transcribe an audio or voice file to text using OpenAI Whisper."""
    try:
        model = _get_whisper()
        result = model.transcribe(file_path)
        text = result.get("text", "").strip()
        logger.info("Transcribed %s: %d chars", file_path, len(text))
        return text or "(no speech detected)"
    except Exception as e:
        logger.exception("Audio transcription failed")
        return f"Transcription failed: {e}"


# ─── Vision (Florence-2, free, local) ────────────────────────────────────────

_florence_model = None
_florence_processor = None

def _get_florence():
    global _florence_model, _florence_processor
    if _florence_model is None:
        import torch
        from transformers import AutoProcessor, AutoModelForCausalLM
        logger.info("Loading Florence-2 vision model (first run downloads ~500MB)...")
        device = "mps" if torch.backends.mps.is_available() else "cpu"
        dtype = torch.float16 if device == "mps" else torch.float32
        _florence_processor = AutoProcessor.from_pretrained(
            "microsoft/Florence-2-base", trust_remote_code=True
        )
        _florence_model = AutoModelForCausalLM.from_pretrained(
            "microsoft/Florence-2-base", torch_dtype=dtype, trust_remote_code=True
        ).to(device)
        logger.info("Florence-2 ready on %s.", device)
    return _florence_model, _florence_processor


def _florence_vision(image_path: str) -> str:
    """Run Florence-2 locally for image description + OCR."""
    try:
        import torch
        from PIL import Image as PILImage

        model, processor = _get_florence()
        device = next(model.parameters()).device
        dtype = next(model.parameters()).dtype
        image = PILImage.open(image_path).convert("RGB")

        parts = []

        # Dense caption — what's in the image
        for task, label in [("<MORE_DETAILED_CAPTION>", "Description"), ("<OCR>", "Text in image")]:
            inputs = processor(text=task, images=image, return_tensors="pt")
            inputs = {k: v.to(device) if hasattr(v, "to") else v for k, v in inputs.items()}
            if "pixel_values" in inputs:
                inputs["pixel_values"] = inputs["pixel_values"].to(dtype)

            with torch.no_grad():
                generated_ids = model.generate(
                    input_ids=inputs["input_ids"],
                    pixel_values=inputs["pixel_values"],
                    max_new_tokens=512,
                    num_beams=3,
                )
            result = processor.batch_decode(generated_ids, skip_special_tokens=False)[0]
            parsed = processor.post_process_generation(result, task=task, image_size=(image.width, image.height))
            value = parsed.get(task, "").strip()
            if value:
                parts.append(f"{label}: {value}")

        return "\n\n".join(parts) if parts else "(could not analyse image)"

    except Exception as e:
        logger.exception("Florence-2 vision failed")
        return ""


# ─── EasyOCR fallback ────────────────────────────────────────────────────────

_ocr_reader = None

def _get_ocr():
    global _ocr_reader
    if _ocr_reader is None:
        import easyocr
        logger.info("Loading EasyOCR...")
        _ocr_reader = easyocr.Reader(["en"], gpu=False)
        logger.info("EasyOCR ready.")
    return _ocr_reader


def _claude_vision(image_path: str, prompt: str = "Describe what you see in this image in detail. Extract any text present.") -> str:
    """Use Claude API for vision if API key is available."""
    try:
        import anthropic
        with open(image_path, "rb") as f:
            image_data = base64.standard_b64encode(f.read()).decode("utf-8")

        suffix = Path(image_path).suffix.lower()
        media_type_map = {
            ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".png": "image/png", ".gif": "image/gif", ".webp": "image/webp",
        }
        media_type = media_type_map.get(suffix, "image/jpeg")

        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        message = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            messages=[{
                "role": "user",
                "content": [
                    {"type": "image", "source": {"type": "base64", "media_type": media_type, "data": image_data}},
                    {"type": "text", "text": prompt},
                ],
            }],
        )
        return message.content[0].text
    except Exception as e:
        logger.exception("Claude vision failed")
        return ""


def read_image(image_path: str) -> str:
    """Extract text and description from an image.
    Priority: Claude API (if key set) → Florence-2 (free, local) → EasyOCR fallback.
    """
    # Best quality: Claude vision API
    if ANTHROPIC_API_KEY:
        result = _claude_vision(image_path)
        if result:
            return result

    # Free local: Florence-2 (description + OCR)
    result = _florence_vision(image_path)
    if result:
        return result

    # Last resort: EasyOCR (text only)
    try:
        reader = _get_ocr()
        results = reader.readtext(image_path, detail=0, paragraph=True)
        text = "\n".join(results).strip()
        return text if text else "(no text detected in image)"
    except Exception as e:
        logger.exception("OCR failed")
        return f"Image reading failed: {e}"


# ─── Documents ───────────────────────────────────────────────────────────────

def parse_document(file_path: str) -> str:
    """Extract text from PDF, DOCX, or plain text files."""
    path = Path(file_path)
    suffix = path.suffix.lower()

    try:
        if suffix == ".pdf":
            import pdfplumber
            with pdfplumber.open(file_path) as pdf:
                pages = [p.extract_text() or "" for p in pdf.pages]
            text = "\n\n".join(p for p in pages if p.strip())
            return text[:8000] if text else "(no text found in PDF)"

        elif suffix in (".docx", ".doc"):
            from docx import Document
            doc = Document(file_path)
            text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
            return text[:8000] if text else "(no text found in document)"

        elif suffix in (".txt", ".md", ".csv"):
            return path.read_text(errors="replace")[:8000]

        elif suffix in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"):
            return read_image(file_path)

        else:
            return f"Unsupported file type: {suffix}"

    except Exception as e:
        logger.exception("Document parsing failed")
        return f"Parsing failed: {e}"


# ─── Unified entry point ─────────────────────────────────────────────────────

def process_media(file_path: str, media_type: str = "auto") -> dict:
    """
    Process any media file. Returns:
      { "type": "audio|image|document", "text": "...", "summary": "..." }
    """
    path = Path(file_path)
    suffix = path.suffix.lower()

    if media_type == "auto":
        if suffix in (".ogg", ".mp3", ".wav", ".m4a", ".flac", ".opus", ".oga"):
            media_type = "audio"
        elif suffix in (".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"):
            media_type = "image"
        else:
            media_type = "document"

    if media_type == "audio":
        text = transcribe_audio(file_path)
        return {"type": "audio", "text": text}

    elif media_type == "image":
        text = read_image(file_path)
        return {"type": "image", "text": text}

    else:
        text = parse_document(file_path)
        return {"type": "document", "text": text}
