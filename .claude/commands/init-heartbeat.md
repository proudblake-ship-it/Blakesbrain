# Init Heartbeat

> Build a proactive heartbeat that runs every 30 minutes, checks your memory,
> and sends a Telegram notification only if something is worth knowing about.
> Run this after /init-telegram — requires a working Telegram bot.

## Before You Start

Confirm the user has:
1. A working `telegram_bot.py` with `TELEGRAM_BOT_TOKEN` and `ALLOWED_CHAT_IDS` in `.env`
2. Claude Code installed and accessible via `claude` CLI

---

## Steps

### 1 — Study OpenClaw's Heartbeat

Check if `./openclaw` is present in the workspace. If so, read:
- `./openclaw/` — look for any heartbeat, scheduler, or proactive notification files
- Study how they determine "worth notifying about" vs staying silent

If OpenClaw is not cloned, clone it first:
```bash
git clone https://github.com/openclaw/openclaw.git
```

### 2 — Build `heartbeat.py`

Create `heartbeat.py` in the workspace root with this behaviour:

**Core loop (every 30 minutes):**
1. Read `Soul.md`, `User.md`, `Memory.md`
2. Read today's daily log `memory/YYYY-MM-DD.md` if it exists
3. Build a context string from the above
4. Ask Claude (via subprocess CLI) whether anything in the context is worth a proactive notification — use this system prompt pattern:

```
You are a proactive assistant reviewing the user's memory and today's log.
Your job is to decide if anything is worth sending a Telegram notification about.

Rules:
- Only notify if there is something genuinely actionable or time-sensitive
- Do NOT notify for general summaries, routine information, or things already known
- Do NOT repeat a notification sent in the last 24 hours (check heartbeat_log.json)
- If nothing is worth notifying: respond with exactly: NO_NOTIFICATION
- If something IS worth notifying: respond with a short Telegram message (under 100 words)

Context:
{context}
```

5. If Claude responds with `NO_NOTIFICATION` → log the run to `heartbeat_debug.log` and exit silently
6. If Claude responds with a message → check `heartbeat_log.json` for duplicates within 24h
   - If duplicate: skip, log to debug
   - If new: send via Telegram bot API, log to both `heartbeat_debug.log` and `heartbeat_log.json`

**Subprocess pattern (same as bot — no API key, uses Claude subscription):**
```python
import subprocess, shutil, os, json

def ask_claude(prompt: str) -> str:
    claude_path = shutil.which("claude")
    env = {k: v for k, v in os.environ.items()
           if k not in {"ANTHROPIC_API_KEY", "CLAUDECODE"}
           and not k.startswith("CLAUDE_CODE")}
    result = subprocess.run(
        [claude_path, "-p", "--output-format", "json",
         "--dangerously-skip-permissions",
         prompt],
        capture_output=True, text=True, env=env, timeout=120
    )
    data = json.loads(result.stdout)
    return data.get("result") or data.get("content") or ""
```

**`heartbeat_log.json` structure:**
```json
{
  "notifications": [
    {
      "timestamp": "2026-03-29T08:00:00",
      "message_hash": "abc123",
      "message_preview": "First 50 chars of message..."
    }
  ]
}
```

**`heartbeat_debug.log` format:**
```
[2026-03-29 08:00:00] RUN — context loaded (Soul.md, User.md, Memory.md, 2026-03-29.md)
[2026-03-29 08:00:12] CLAUDE — responded: NO_NOTIFICATION
[2026-03-29 08:00:12] DONE — silent run

[2026-03-29 08:30:00] RUN — context loaded
[2026-03-29 08:30:14] CLAUDE — notification triggered: "Your invoice to..."
[2026-03-29 08:30:15] SENT — Telegram message sent
[2026-03-29 08:30:15] DONE
```

### 3 — Wire Heartbeat into bot.py

Modify `telegram_bot.py` (or `bot.py`) to start `heartbeat.py` as a background subprocess when the bot starts:

```python
import subprocess, sys, os

def start_heartbeat():
    """Start heartbeat.py as a background process."""
    heartbeat_path = os.path.join(os.path.dirname(__file__), "heartbeat.py")
    if os.path.exists(heartbeat_path):
        subprocess.Popen(
            [sys.executable, heartbeat_path],
            stdout=open("heartbeat_debug.log", "a"),
            stderr=subprocess.STDOUT
        )
        print("Heartbeat started.")
    else:
        print("heartbeat.py not found — skipping heartbeat.")

# Call at bot startup, before polling begins
start_heartbeat()
```

### 4 — Test It

1. Start the bot: `python3 telegram_bot.py`
2. Confirm heartbeat starts (check first lines of `heartbeat_debug.log`)
3. Manually trigger a run to verify Telegram delivery:
   ```bash
   python3 heartbeat.py --run-now
   ```
   (Add a `--run-now` flag that skips the 30-minute wait and runs immediately)

### 5 — Confirm Success

Tell the user:
- `heartbeat.py` runs every 30 minutes in the background
- It sends a Telegram message only when something is worth knowing
- Full run log: `heartbeat_debug.log`
- Deduplication tracker: `heartbeat_log.json`
- It starts automatically whenever `telegram_bot.py` starts

---

## Notes

- The heartbeat uses the same subprocess + env-stripping pattern as the bot — no API key needed
- 30-minute interval is the default. User can change the `HEARTBEAT_INTERVAL = 1800` constant
- The 24-hour deduplication uses a hash of the message content — similar messages within 24h are suppressed
- If `telegram_bot.py` is stopped, the heartbeat stops too (it's a child process)
- For always-on heartbeat independent of the bot, use launchd/systemd (see README-ADVANCED.md)
