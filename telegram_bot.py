import os
import json
import shutil
import subprocess
import sys
import logging
import tempfile
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

load_dotenv()

# Outlook integration (optional — requires Azure App Registration)
try:
    import outlook_client
    OUTLOOK_ENABLED = outlook_client.is_configured()
except ImportError:
    OUTLOOK_ENABLED = False

# Media transcription (faster-whisper + EasyOCR)
try:
    import transcriber
    TRANSCRIBER_ENABLED = True
except ImportError:
    TRANSCRIBER_ENABLED = False

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ALLOWED_CHAT_IDS = set(int(x.strip()) for x in os.getenv("ALLOWED_CHAT_IDS", "").split(",") if x.strip())

WORKSPACE = Path(__file__).parent
MEMORY_DIR = WORKSPACE / "memory"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

# Per-chat conversation history (in memory only, cleared on /clear or restart)
conversation_history: dict[int, list[dict]] = {}


def load_context() -> str:
    parts = []

    for fname in ["Soul.md", "User.md", "Memory.md"]:
        fpath = WORKSPACE / fname
        if fpath.exists():
            parts.append(f"=== {fname} ===\n{fpath.read_text()}")

    context_files = [
        "business-info.md",
        "products.md",
        "strategy.md",
        "current-data.md",
        "competitor-positioning.md",
        "personal-info.md",
    ]
    for fname in context_files:
        fpath = WORKSPACE / "context" / fname
        if fpath.exists():
            parts.append(f"=== context/{fname} ===\n{fpath.read_text()}")

    todo = WORKSPACE / "tasks" / "todo.md"
    if todo.exists():
        parts.append(f"=== Active Tasks ===\n{todo.read_text()}")

    today = datetime.now().strftime("%Y-%m-%d")
    daily_log = MEMORY_DIR / f"{today}.md"
    if daily_log.exists():
        parts.append(f"=== Today's Session Log ({today}) ===\n{daily_log.read_text()}")

    return "\n\n".join(parts)


def call_claude(system_context: str, user_message: str) -> str:
    claude_path = shutil.which("claude")
    if not claude_path:
        return "Error: claude CLI not found. Make sure Claude Code is installed."

    # Strip Claude Code env vars to avoid nested session conflicts
    env = {
        k: v for k, v in os.environ.items()
        if k not in {"ANTHROPIC_API_KEY", "CLAUDECODE"}
        and not k.startswith("CLAUDE_CODE")
    }

    try:
        result = subprocess.run(
            [
                claude_path, "-p",
                "--output-format", "json",
                "--dangerously-skip-permissions",
                "--append-system-prompt", system_context,
                user_message,
            ],
            capture_output=True,
            text=True,
            env=env,
            timeout=120,
        )
        if result.returncode != 0:
            logger.error("Claude stderr: %s", result.stderr)
            return f"Claude returned an error. Please try again."

        data = json.loads(result.stdout)
        return data.get("result") or data.get("content") or str(data)

    except subprocess.TimeoutExpired:
        return "Request timed out. Try a shorter message."
    except json.JSONDecodeError:
        return result.stdout.strip() or "Unexpected response from Claude."
    except Exception as e:
        logger.exception("call_claude failed")
        return f"Error: {e}"


def append_to_daily_log(user_msg: str, assistant_msg: str):
    MEMORY_DIR.mkdir(exist_ok=True)
    today = datetime.now().strftime("%Y-%m-%d")
    log_path = MEMORY_DIR / f"{today}.md"
    ts = datetime.now().strftime("%H:%M")
    entry = f"\n## {ts} — Telegram\n**User:** {user_msg}\n**Assistant:** {assistant_msg}\n"
    with open(log_path, "a") as f:
        f.write(entry)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        return
    conversation_history[chat_id] = []
    await update.message.reply_text(
        "Brain online. I have your full context loaded — Soul, User, Memory, and today's log. What do you need?"
    )


async def clear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        return
    conversation_history[chat_id] = []
    await update.message.reply_text("Conversation history cleared.")


async def go(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        return
    conversation_history[chat_id] = []
    await context.bot.send_chat_action(chat_id=chat_id, action="typing")
    system_context = load_context()

    email_context = ""
    if OUTLOOK_ENABLED:
        emails = outlook_client.get_inbox(limit=5)
        if emails:
            email_context = f"\n\n=== Unread Emails ({len(emails)}) ===\n"
            for e in emails:
                sender = e.get("sender", {}).get("emailAddress", {}).get("name", "?")
                subject = e.get("subject") or "(no subject)"
                preview = e.get("bodyPreview", "")[:100].replace("\r\n", " ")
                email_context += f"- {sender}: {subject} — {preview}\n"

    prime_prompt = (
        "You are being primed for a Telegram session with Blake. "
        "Read the context provided and introduce yourself in 3-4 short lines: "
        "confirm you're loaded and ready, name 1-2 active priorities you can see from Memory or context, "
        f"mention unread email count if any{', and flag anything urgent from the email list' if email_context else ''}. "
        "Ask what Blake needs. Be direct, no fluff."
    )
    response = call_claude(system_context + email_context, prime_prompt)
    await update.message.reply_text(response)
    append_to_daily_log("/go", response)


async def inbox(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        return
    await context.bot.send_chat_action(chat_id=chat_id, action="typing")

    if not OUTLOOK_ENABLED:
        await update.message.reply_text(
            "Outlook not connected yet. Complete the Azure App Registration and run:\n"
            "python3 outlook_client.py --auth"
        )
        return

    emails = outlook_client.get_inbox(limit=10)
    summary = outlook_client.format_inbox_summary(emails)
    await update.message.reply_text(summary)
    append_to_daily_log("/inbox", f"Showed {len(emails)} unread emails")


async def draft(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        return
    await context.bot.send_chat_action(chat_id=chat_id, action="typing")

    if not OUTLOOK_ENABLED:
        await update.message.reply_text(
            "Outlook not connected yet. Complete the Azure App Registration and run:\n"
            "python3 outlook_client.py --auth"
        )
        return

    args = context.args
    if not args:
        await update.message.reply_text(
            "Usage: /draft <to@email.com> | <subject> | <body>\n"
            "Separate to, subject, and body with ` | `"
        )
        return

    raw = " ".join(args)
    parts = [p.strip() for p in raw.split("|")]
    if len(parts) < 3:
        await update.message.reply_text("Need: to | subject | body (separated by |)")
        return

    to, subject, body = parts[0], parts[1], parts[2]
    result = outlook_client.create_draft(to=to, subject=subject, body=body)

    if "error" in result:
        await update.message.reply_text(f"Draft failed: {result['error']}")
    else:
        await update.message.reply_text(f"Draft saved to Outlook:\nTo: {to}\nSubject: {subject}")
    append_to_daily_log(f"/draft to {to}", f"Subject: {subject}")


async def _download_file(bot, file_id: str, suffix: str) -> str:
    """Download a Telegram file to a temp path and return the path."""
    tg_file = await bot.get_file(file_id)
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    await tg_file.download_to_drive(tmp.name)
    return tmp.name


async def _send_chunked(update: Update, text: str):
    for chunk in [text[i:i+4000] for i in range(0, len(text), 4000)]:
        await update.message.reply_text(chunk)


async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        return
    if not TRANSCRIBER_ENABLED:
        await update.message.reply_text("Transcription not available.")
        return

    await context.bot.send_chat_action(chat_id=chat_id, action="typing")
    voice = update.message.voice or update.message.audio
    file_path = await _download_file(context.bot, voice.file_id, ".ogg")

    try:
        result = transcriber.process_media(file_path, "audio")
        transcript = result["text"]
        await update.message.reply_text(f"Transcript:\n{transcript}")

        # Pass transcript to Claude for a response
        system_context = load_context()
        response = call_claude(system_context, f"[Voice message transcript]: {transcript}")
        await _send_chunked(update, response)
        append_to_daily_log(f"[voice] {transcript}", response)
    finally:
        Path(file_path).unlink(missing_ok=True)


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        return
    if not TRANSCRIBER_ENABLED:
        await update.message.reply_text("Image reading not available.")
        return

    await context.bot.send_chat_action(chat_id=chat_id, action="typing")
    photo = update.message.photo[-1]  # highest resolution
    file_path = await _download_file(context.bot, photo.file_id, ".jpg")
    caption = update.message.caption or ""

    try:
        result = transcriber.process_media(file_path, "image")
        extracted = result["text"]

        user_prompt = f"[Image content]: {extracted}"
        if caption:
            user_prompt += f"\n[Caption from user]: {caption}"

        system_context = load_context()
        response = call_claude(system_context, user_prompt)
        await _send_chunked(update, response)
        append_to_daily_log(f"[image]{' — ' + caption if caption else ''}", response)
    finally:
        Path(file_path).unlink(missing_ok=True)


async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        return
    if not TRANSCRIBER_ENABLED:
        await update.message.reply_text("Document parsing not available.")
        return

    await context.bot.send_chat_action(chat_id=chat_id, action="typing")
    doc = update.message.document
    filename = doc.file_name or "document"
    suffix = Path(filename).suffix or ".bin"
    file_path = await _download_file(context.bot, doc.file_id, suffix)
    caption = update.message.caption or ""

    try:
        result = transcriber.process_media(file_path, "auto")
        extracted = result["text"]

        user_prompt = f"[Document: {filename}]\n{extracted}"
        if caption:
            user_prompt += f"\n[User instruction]: {caption}"
        else:
            user_prompt += "\nSummarise this document and flag anything important."

        system_context = load_context()
        response = call_claude(system_context, user_prompt)
        await _send_chunked(update, response)
        append_to_daily_log(f"[doc: {filename}]", response)
    finally:
        Path(file_path).unlink(missing_ok=True)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    if chat_id not in ALLOWED_CHAT_IDS:
        logger.warning("Blocked message from unauthorized chat_id: %s", chat_id)
        return

    user_text = update.message.text or ""
    if not user_text.strip():
        return

    await context.bot.send_chat_action(chat_id=chat_id, action="typing")

    system_context = load_context()
    response = call_claude(system_context, user_text)

    if len(response) > 4000:
        for chunk in [response[i:i+4000] for i in range(0, len(response), 4000)]:
            await update.message.reply_text(chunk)
    else:
        await update.message.reply_text(response)

    append_to_daily_log(user_text, response)


def start_background_process(script_name: str):
    script_path = WORKSPACE / script_name
    if not script_path.exists():
        logger.warning("%s not found — skipping", script_name)
        return
    log_path = WORKSPACE / script_name.replace(".py", ".log")
    proc = subprocess.Popen(
        [sys.executable, str(script_path)],
        stdout=open(log_path, "a"),
        stderr=subprocess.STDOUT,
    )
    logger.info("Started %s (pid %s)", script_name, proc.pid)


def main():
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN not set in .env")
    if not ALLOWED_CHAT_IDS:
        raise ValueError("ALLOWED_CHAT_IDS not set in .env")

    start_background_process("heartbeat.py")
    start_background_process("daily_sync.py")

    app = (
        ApplicationBuilder()
        .token(TELEGRAM_BOT_TOKEN)
        .read_timeout(1800)
        .write_timeout(60)
        .connect_timeout(30)
        .build()
    )
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("clear", clear))
    app.add_handler(CommandHandler("go", go))
    app.add_handler(CommandHandler("inbox", inbox))
    app.add_handler(CommandHandler("draft", draft))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.VOICE | filters.AUDIO, handle_voice))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))

    logger.info("Bot starting. Allowed IDs: %s", ALLOWED_CHAT_IDS)
    app.run_polling(timeout=1800)


if __name__ == "__main__":
    main()
