import os
import json
import shutil
import subprocess
import sys
import logging
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

load_dotenv()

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
    prime_prompt = (
        "You are being primed for a Telegram session with Blake. "
        "Read the context provided and introduce yourself in 3-4 short lines: "
        "confirm you're loaded and ready, name 1-2 active priorities you can see from Memory or context, "
        "and ask what Blake needs. Be direct, no fluff."
    )
    response = call_claude(system_context, prime_prompt)
    await update.message.reply_text(response)
    append_to_daily_log("/go", response)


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

    # Telegram max message length is 4096 chars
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
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Bot starting. Allowed IDs: %s", ALLOWED_CHAT_IDS)
    app.run_polling(timeout=1800)


if __name__ == "__main__":
    main()
