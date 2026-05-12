# Telegram Setup

Connect your AI Brain to your phone via Telegram. Two options — pick one.

---

## Before Either Option

1. Open Telegram → search **@BotFather** → send `/newbot`
2. Give it a name and username → copy the token it gives you
3. Search **@userinfobot** → send any message → copy your numeric user ID

---

## Option A — Python Subprocess

No API key needed. Uses your existing Claude subscription.

**Step 1 — Build the bot** (paste into Claude Code):
```
Build me a Telegram bot adapter for my second brain. It should receive
my Telegram messages, read my Soul.md, User.md, Memory.md, and today's
log before every reply, then send the message to Claude and return the
response to Telegram. Append every exchange to today's log. Only respond
to my user ID [YOUR_USER_ID]. My Telegram token is [YOUR_TOKEN].
```
> Or type `/init-telegram` — it asks for your token and user ID automatically.

**Step 2 — Upgrade to CLI mode** (paste as follow-up):
```
Rewrite telegram_bot.py to use subprocess to call the Claude CLI directly
instead of any API key. This way it uses my existing Claude subscription.
Strip the Claude Code environment variables from the subprocess so there
is no nested session conflict.
```

**Step 3 — Start it:**
```bash
python3 telegram_bot.py
```
Keep it running in background: `nohup python3 telegram_bot.py &`
Stop it: `pkill -f telegram_bot.py`

---

## Option B — Official Plugin (Bun)

Native Claude Code integration. No Python, no separate process.

**Step 1 — Install Bun:**

Mac / Linux:
```bash
curl -fsSL https://bun.com/install | bash
```
Windows (PowerShell):
```powershell
powershell -c "irm bun.sh/install.ps1|iex"
```
Restart your terminal.

**Step 2 — Install the plugin:**
```bash
claude mcp add-from-github anthropics/claude-plugins-official --subdir telegram
```
Enter your bot token and user ID when prompted.

**Step 3 — Restart Claude Code:**
```bash
claude
```

Telegram is now a native channel in your Claude Code session.

---

*Requires: Claude Code + Claude Pro subscription. Option A also needs Python 3.*
