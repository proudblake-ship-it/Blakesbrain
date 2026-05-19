import os
import json
import shutil
import subprocess
import hashlib
import logging
import argparse
import time
import requests
from datetime import datetime, timedelta
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

WORKSPACE = Path(__file__).parent
MEMORY_DIR = WORKSPACE / "memory"
LOG_FILE = WORKSPACE / "heartbeat_debug.log"
TRACKER_FILE = WORKSPACE / "heartbeat_log.json"
HEARTBEAT_INTERVAL = 1800  # seconds

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ALLOWED_CHAT_IDS = [int(x.strip()) for x in os.getenv("ALLOWED_CHAT_IDS", "").split(",") if x.strip()]


def log(msg: str):
    entry = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    print(entry)
    with open(LOG_FILE, "a") as f:
        f.write(entry + "\n")


def load_context() -> str:
    parts = []
    loaded = []

    for fname in ["Soul.md", "User.md", "Memory.md"]:
        fpath = WORKSPACE / fname
        if fpath.exists():
            parts.append(f"=== {fname} ===\n{fpath.read_text()}")
            loaded.append(fname)

    todo = WORKSPACE / "tasks" / "todo.md"
    if todo.exists():
        parts.append(f"=== tasks/todo.md ===\n{todo.read_text()}")
        loaded.append("todo.md")

    today = datetime.now().strftime("%Y-%m-%d")
    daily_log = MEMORY_DIR / f"{today}.md"
    if daily_log.exists():
        parts.append(f"=== Today's Session Log ({today}) ===\n{daily_log.read_text()}")
        loaded.append(today + ".md")

    log(f"RUN — context loaded ({', '.join(loaded)})")
    return "\n\n".join(parts)


def ask_claude(prompt: str) -> str:
    claude_path = shutil.which("claude")
    if not claude_path:
        return "NO_NOTIFICATION"

    env = {
        k: v for k, v in os.environ.items()
        if k not in {"ANTHROPIC_API_KEY", "CLAUDECODE"}
        and not k.startswith("CLAUDE_CODE")
    }

    try:
        result = subprocess.run(
            [claude_path, "-p", "--output-format", "json",
             "--dangerously-skip-permissions", prompt],
            capture_output=True, text=True, env=env, timeout=120
        )
        data = json.loads(result.stdout)
        return data.get("result") or data.get("content") or "NO_NOTIFICATION"
    except Exception as e:
        log(f"ERROR — Claude call failed: {e}")
        return "NO_NOTIFICATION"


def load_tracker() -> dict:
    if TRACKER_FILE.exists():
        try:
            return json.loads(TRACKER_FILE.read_text())
        except Exception:
            pass
    return {"notifications": []}


def save_tracker(tracker: dict):
    TRACKER_FILE.write_text(json.dumps(tracker, indent=2))


def is_duplicate(message: str, tracker: dict) -> bool:
    msg_hash = hashlib.md5(message.encode()).hexdigest()
    cutoff = datetime.now() - timedelta(hours=24)
    for entry in tracker["notifications"]:
        if entry["message_hash"] == msg_hash:
            ts = datetime.fromisoformat(entry["timestamp"])
            if ts > cutoff:
                return True
    return False


def record_notification(message: str, tracker: dict):
    msg_hash = hashlib.md5(message.encode()).hexdigest()
    tracker["notifications"].append({
        "timestamp": datetime.now().isoformat(),
        "message_hash": msg_hash,
        "message_preview": message[:50],
    })
    # Keep last 100 entries
    tracker["notifications"] = tracker["notifications"][-100:]
    save_tracker(tracker)


def send_telegram(message: str):
    if not TELEGRAM_BOT_TOKEN or not ALLOWED_CHAT_IDS:
        log("ERROR — Telegram not configured")
        return
    for chat_id in ALLOWED_CHAT_IDS:
        try:
            r = requests.post(
                f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage",
                json={"chat_id": chat_id, "text": message},
                timeout=10,
            )
            r.raise_for_status()
        except Exception as e:
            log(f"ERROR — Telegram send failed: {e}")


def run_check():
    log("RUN — starting heartbeat check")
    context = load_context()

    prompt = f"""You are a proactive assistant reviewing the user's memory and today's log.
Your job is to decide if anything is worth sending a Telegram notification about.

Rules:
- Only notify if there is something genuinely actionable or time-sensitive
- Do NOT notify for general summaries, routine information, or things already known
- Do NOT notify if there is nothing meaningful to say
- If nothing is worth notifying: respond with exactly: NO_NOTIFICATION
- If something IS worth notifying: respond with a short Telegram message (under 100 words, no fluff)

Context:
{context}"""

    response = ask_claude(prompt).strip()
    log(f"CLAUDE — responded: {response[:80]}")

    if "NO_NOTIFICATION" in response:
        log("DONE — silent run\n")
        return

    tracker = load_tracker()
    if is_duplicate(response, tracker):
        log("DONE — duplicate suppressed\n")
        return

    send_telegram(response)
    record_notification(response, tracker)
    log("SENT — Telegram message sent")
    log("DONE\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-now", action="store_true", help="Run one check immediately then exit")
    args = parser.parse_args()

    if args.run_now:
        run_check()
        return

    log("Heartbeat started — interval: 1800s")
    while True:
        run_check()
        time.sleep(HEARTBEAT_INTERVAL)


if __name__ == "__main__":
    main()
