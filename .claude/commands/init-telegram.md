# Init Telegram

> Connect your AI Brain to Telegram so you can message it from your phone.
> Run this after /init-memory.

## Before You Start

You need two things from Telegram:
1. **Bot token** — from @BotFather → /newbot
2. **Your user ID** — from @userinfobot (send it any message)

Ask the user: "What is your Telegram bot token and your Telegram user ID?"
Wait for them to provide both before proceeding.

---

## Option A — Python Subprocess (Recommended for workshop)

This approach uses Python and calls the Claude CLI via subprocess. No API key needed — uses your existing Claude subscription.

### Steps

1. **Check dependencies** — ensure `python-telegram-bot` and `python-dotenv` are available:
   ```bash
   pip install python-telegram-bot python-dotenv requests
   ```

2. **Add credentials to .env** — append to the `.env` file (create it from `.env.example` if missing):
   ```
   TELEGRAM_BOT_TOKEN=<token provided by user>
   ALLOWED_CHAT_IDS=<user ID provided by user>
   ```

3. **Build `telegram_bot.py`** in the workspace root with this behaviour:
   - Load `TELEGRAM_BOT_TOKEN` and `ALLOWED_CHAT_IDS` from `.env`
   - On every incoming message from an allowed chat ID:
     - Read `Soul.md` (agent persona + tone)
     - Read `User.md` (user profile)
     - Read `Memory.md` (long-term memory)
     - Read today's daily log `memory/YYYY-MM-DD.md` if it exists
     - Combine into a system context string
     - **Call Claude via subprocess (CLI), NOT the API** — this uses the user's existing Claude subscription:
       ```python
       import subprocess, shutil, os, json

       def call_claude(system_context: str, user_message: str) -> str:
           claude_path = shutil.which("claude")
           env = {k: v for k, v in os.environ.items()
                  if k not in {"ANTHROPIC_API_KEY", "CLAUDECODE"}
                  and not k.startswith("CLAUDE_CODE")}
           result = subprocess.run(
               [claude_path, "-p", "--output-format", "json",
                "--dangerously-skip-permissions",
                "--append-system-prompt", system_context,
                user_message],
               capture_output=True, text=True, env=env, timeout=120
           )
           data = json.loads(result.stdout)
           return data.get("result") or data.get("content") or str(data)
       ```
     - Strip Claude Code env vars from subprocess (`ANTHROPIC_API_KEY`, `CLAUDECODE`, anything starting with `CLAUDE_CODE`) to avoid nested session conflicts
     - Parse the JSON response and send the result back to Telegram
     - Append the exchange (`User: ... / Assistant: ...`) to `memory/YYYY-MM-DD.md`
   - Ignore messages from any chat ID not in `ALLOWED_CHAT_IDS`
   - Support `/start` command: respond with a confirmation message
   - Support `/clear` command: reset in-memory conversation history for this chat
   - Handle errors gracefully — send a short error message rather than crashing

4. **Start the bot**:
   ```bash
   python3 telegram_bot.py
   ```
   Then send a message to the bot on Telegram. It should reply using the workspace context.

5. **Confirm success** — tell the user:
   - The bot is running: `python3 telegram_bot.py`
   - To keep it running in background: `nohup python3 telegram_bot.py &`
   - To stop it: `pkill -f telegram_bot.py`

---

## Option B — Official Plugin with Bun (Native Claude Code)

This approach uses the official Anthropic Telegram plugin. Telegram becomes a native channel inside Claude Code — no Python, no background process.

### Steps

1. **Install Bun** (JavaScript runtime required by the plugin):

   Mac / Linux:
   ```bash
   curl -fsSL https://bun.com/install | bash
   ```

   Windows (PowerShell):
   ```powershell
   powershell -c "irm bun.sh/install.ps1|iex"
   ```
   Restart terminal after installing.

2. **Install the Telegram plugin**:
   ```bash
   claude mcp add-from-github anthropics/claude-plugins-official --subdir telegram
   ```
   When prompted, enter the bot token and user ID.

3. **Restart Claude Code**:
   ```bash
   claude
   ```

4. **Test** — send a message to the bot on Telegram. It arrives as a native channel message in Claude Code.

---

## Notes

- Only one user ID is typically needed. Use `ALLOWED_CHAT_IDS` as comma-separated list if needed (Option A).
- Option A reads memory files fresh on every message — no restart needed when context files are updated.
- Option B is native — no separate process to manage, but requires Bun installed.
- Do NOT hardcode the token or user ID in Python files — always read from `.env` (Option A).
