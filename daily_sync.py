import os
import json
import shutil
import subprocess
import time
import requests
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

WORKSPACE = Path(__file__).parent
MEMORY_DIR = WORKSPACE / "memory"
LOG_FILE = WORKSPACE / "daily_sync.log"

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ALLOWED_CHAT_IDS = [int(x.strip()) for x in os.getenv("ALLOWED_CHAT_IDS", "").split(",") if x.strip()]

SYNC_HOUR = 7
SYNC_MINUTE = 30


def log(msg: str):
    entry = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    print(entry)
    with open(LOG_FILE, "a") as f:
        f.write(entry + "\n")


def load_context() -> str:
    parts = []
    today = datetime.now().strftime("%Y-%m-%d")

    for fname in ["Soul.md", "Memory.md", "User.md"]:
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

    daily_log = MEMORY_DIR / f"{today}.md"
    if daily_log.exists():
        parts.append(f"=== Today's Log (so far) ===\n{daily_log.read_text()}")

    return "\n\n".join(parts)


def ask_claude(prompt: str) -> str:
    claude_path = shutil.which("claude")
    if not claude_path:
        return "Error: claude CLI not found."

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
        return data.get("result") or data.get("content") or ""
    except Exception as e:
        log(f"ERROR — Claude call failed: {e}")
        return ""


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


def run_daily_sync():
    log("SYNC — running daily briefing")
    today = datetime.now().strftime("%A, %d %B %Y")
    context = load_context()

    prompt = f"""Today is {today}. You are producing Blake's daily morning briefing for Telegram.

Read the context below and write a sharp, useful briefing in under 150 words.

Include:
1. One sentence on the most important thing to focus on today (from strategy/tasks)
2. Any active or overdue tasks worth flagging
3. Any open items from Memory worth actioning today
4. Close with one short sentence — what winning today looks like

No fluff. No filler. No AI language. Write like a sharp EA, not a chatbot.

Context:
{context}"""

    response = ask_claude(prompt).strip()
    if not response:
        log("SYNC — no response from Claude, skipping")
        return

    header = f"Good morning — {today}\n\n"
    send_telegram(header + response)
    log("SYNC — daily briefing sent")


def consolidate_memory():
    """Read today's session log and append any durable facts to Memory.md."""
    today = datetime.now().strftime("%Y-%m-%d")
    daily_log = MEMORY_DIR / f"{today}.md"
    if not daily_log.exists():
        log("MEMORY — no session log to consolidate")
        return

    memory_file = WORKSPACE / "Memory.md"
    existing_memory = memory_file.read_text() if memory_file.exists() else ""
    session_log = daily_log.read_text()

    prompt = f"""You are reviewing today's session log for Blake's AI brain.
Extract ONLY genuinely new, durable facts worth adding to long-term Memory.md.

Rules:
- Only extract facts that are NEW (not already in Memory.md)
- Skip conversation filler, routine tasks, and one-off exchanges
- Include: decisions made, new contacts/relationships, product/strategy changes, preferences stated, commitments given
- Format as clean bullet points ready to append to Memory.md
- If nothing is worth keeping, respond with exactly: NOTHING_NEW

Existing Memory.md (for deduplication):
{existing_memory[:3000]}

Today's session log:
{session_log[:4000]}"""

    result = ask_claude(prompt).strip()
    log(f"MEMORY — Claude responded: {result[:80]}")

    if "NOTHING_NEW" in result or not result:
        log("MEMORY — nothing new to consolidate")
        return

    timestamp = datetime.now().strftime("%Y-%m-%d")
    addition = f"\n\n---\n\n## Consolidated from {timestamp}\n\n{result}"
    with open(memory_file, "a") as f:
        f.write(addition)
    log("MEMORY — Memory.md updated")
    send_telegram(f"Memory updated from today's session:\n\n{result[:500]}")


def main():
    log("Daily sync started — morning briefing {:02d}:{:02d}, memory consolidation 21:00".format(SYNC_HOUR, SYNC_MINUTE))
    sent_today = None
    consolidated_today = None

    while True:
        now = datetime.now()
        today_str = now.strftime("%Y-%m-%d")

        if now.hour == SYNC_HOUR and now.minute == SYNC_MINUTE and sent_today != today_str:
            run_daily_sync()
            sent_today = today_str

        if now.hour == 21 and now.minute == 0 and consolidated_today != today_str:
            consolidate_memory()
            consolidated_today = today_str

        time.sleep(60)


if __name__ == "__main__":
    main()
