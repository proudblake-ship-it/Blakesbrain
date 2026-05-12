# AIOS Starter Kit

Your AI Operating System. Set up in a few hours. Runs your business from day one.

> **Telegram setup:** This guide uses the **Python subprocess method** (Option A).
> For the native Claude Code plugin method, see [README-ADVANCED.md](README-ADVANCED.md).

---

## Step 1 — Install Claude Code & Google Workspace CLI

You'll need Node.js first. If you don't have it: https://nodejs.org

```bash
npm install -g @anthropic-ai/claude-code
npm install -g @googleworkspace/cli
```

Then authenticate Google Workspace:
```bash
gws auth login
```
This opens your browser — sign in with your Google account. Done.

---

## Step 2 — Create Your Workspace

```bash
mkdir ~/Desktop/My-AI-Brain
cd ~/Desktop/My-AI-Brain
```

---

## Step 3 — Copy the Starter Kit

Copy all the files from this starter kit into your workspace folder. Keep the folder structure exactly as-is.

---

## Step 4 — Build Your Memory System

Clone the OpenClaw reference architecture so your AI can study it:

```bash
cd ~/Desktop/My-AI-Brain
git clone https://github.com/openclaw/openclaw.git
```

Then open Claude Code in your workspace and run this prompt:

```
1. Go to the OpenClaw repository I just cloned (./openclaw).
2. Study how they built their memory system.
3. Then build me my own version inside my current folder.
4. Use markdown files for storage and SQLite for search.
5. Create Soul.md, User.md, Memory.md, and agent.md.
6. We need a memory folder for daily logs and a memory.db database.
```

> Or just type `/init-memory` — the slash command does this automatically.

---

## Step 5 — Fill In Your Templates

Open each file and replace the `[PLACEHOLDER]` sections with your real information:

1. **Soul.md** — How your AI should talk and behave
2. **User.md** — Who you are, your role, your goals
3. **context/business-info.md** — Your business, services, location
4. **context/personal-info.md** — Your responsibilities and preferences
5. **context/strategy.md** — Your current priorities and goals
6. **context/current-data.md** — Your metrics and KPIs

---

## Step 6 — Connect Your Phone (Telegram — Option A: Python)

Your AI brain lives on your computer — Telegram is how you talk to it from your phone.

**First, get your credentials (2 min):**

1. Open Telegram → search **@BotFather** → send `/newbot`
2. Give it a name (e.g. `My AI Brain`) and a username (e.g. `myaibrain_bot`)
3. Copy the token it gives you — looks like `123456789:ABCdef...`
4. Search **@userinfobot** → send any message → copy your numeric user ID

**Run this prompt in Claude Code:**

```
Build me a Telegram bot adapter for my second brain. It should receive
my Telegram messages, read my Soul.md, User.md, Memory.md, and today's
log before every reply, then send the message to Claude and return the
response to Telegram. Append every exchange to today's log. Only respond
to my user ID [YOUR_USER_ID]. My Telegram token is [YOUR_TOKEN].
```

**Then paste this follow-up to remove the API key requirement:**

```
Rewrite telegram_bot.py to use subprocess to call the Claude CLI directly
instead of any API key. This way it uses my existing Claude subscription.
Strip the Claude Code environment variables from the subprocess so there
is no nested session conflict.
```

> Or type `/init-telegram` — it guides you through both steps automatically.

**Start the bot:**

```bash
python3 telegram_bot.py
```

Keep it running in the background:
```bash
nohup python3 telegram_bot.py &
```

Stop it:
```bash
pkill -f telegram_bot.py
```

---

## Step 7 — Add a Heartbeat (Proactive Notifications)

The heartbeat runs every 30 minutes, reads your memory and today's log, and sends a Telegram message only if something is worth knowing about. Silent by default — only speaks when it has a reason to.

```
Look at how OpenClaw implemented their heartbeat (./openclaw directory).
Build me a heartbeat.py script that runs every 30 minutes, reads my
memory files and today's log, asks Claude if anything is worth notifying
about, then only sends a Telegram message if yes. Logs everything to
heartbeat_debug.log and prevents repeating notifications within 24 hours
using heartbeat_log.json. Start it automatically when bot.py starts.
```

> Or type `/init-heartbeat` — the slash command runs this automatically.

**Files it creates:**
- `heartbeat.py` — the script
- `heartbeat_debug.log` — full log of every run
- `heartbeat_log.json` — deduplication tracker (no repeat notifications within 24h)

---

## Step 8 — Run Everything Automatically on Startup

Once `telegram_bot.py` and `heartbeat.py` are working, make them start automatically.

### Mac (launchd)

```
Create a macOS launchd plist at ~/Library/LaunchAgents/com.aios-brain.bot.plist
that starts telegram_bot.py and heartbeat.py automatically on login.
Working directory should be ~/Desktop/My-AI-Brain.
Log stdout and stderr to ~/Desktop/My-AI-Brain/logs/.
```

Load it:
```bash
launchctl load ~/Library/LaunchAgents/com.aios-brain.bot.plist
```

### Windows (Task Scheduler)

```
Create a Windows Task Scheduler XML that starts telegram_bot.py and
heartbeat.py automatically on login. Working directory ~/Desktop/My-AI-Brain.
```

### Linux (systemd)

```
Create a systemd user service at ~/.config/systemd/user/aios-brain.service
that starts telegram_bot.py and heartbeat.py on login.
```

---

## Step 9 — Connect 250+ Business Tools (Composio)

Composio connects your brain to Gmail, Xero, Stripe, Notion, GitHub, Slack, HubSpot, and 250+ more — all usable directly from Claude Code.

**Get your API key:** composio.dev → sign up → copy key → add to `.env`:

```
COMPOSIO_API_KEY=your-key-here
```

**Run the setup script:**
```bash
python3 scripts/setup_client.py
```

Or run this prompt:
```
Set up Composio integrations for my brain. Connect: Gmail, Google Calendar,
Notion, Xero, Stripe. Use COMPOSIO_API_KEY from .env. Show me what's
available after connecting.
```

Full integration catalogue: `reference/integrations-catalog.md`

---

## Step 10 — Launch and Prime

```bash
cd ~/Desktop/My-AI-Brain
claude
```

Type `/prime` — your AI loads all your context and is ready to work.

---

## Step 11 — Start Using It

Talk to it like a colleague:

- *"Check my inbox and draft replies"*
- *"Build me a landing page for my business"*
- *"Write a quote for this job"*
- *"Create a Facebook ad for my spring sale"*
- *"Extract the data from this invoice"*
- *"Follow up with my pending leads"*
- *"Scrape this competitor's pricing page"*
- *"Create a plan for [project], then implement it"*

---

## Commands Reference

| Command | What It Does |
|---------|-------------|
| `/prime` | Load all context at session start |
| `/prime-telegram` | Lightweight prime for phone sessions |
| `/inbox` | Full Gmail triage — classify, draft replies, forward to accounting |
| `/create-plan` | Design a detailed implementation plan (saves to `plans/`) |
| `/implement` | Execute a plan created by `/create-plan` |
| `/init-memory` | Bootstrap memory system from OpenClaw |
| `/init-telegram` | Set up Telegram bot — guided, Option A (subprocess) and Option B (plugin) |
| `/init-heartbeat` | Build and wire up the proactive heartbeat script |

---

## Skills Reference

| Skill | Triggers When You Say... |
|-------|--------------------------|
| **Google Workspace** | |
| `gws-gmail-send` | send email, email someone |
| `gws-gmail-triage` | check inbox, unread emails |
| `gws-gmail-reply` | reply to email |
| `gws-calendar-agenda` | what's on today, my schedule |
| `gws-calendar-insert` | schedule meeting, create event |
| `gws-drive` | find file, search drive |
| `gws-sheets-read` | read spreadsheet, check sheet |
| `gws-sheets-append` | add row, log entry |
| `gws-docs-write` | write to doc, append to document |
| `gws-tasks` | tasks, to-do list |
| **Business** | |
| `billing-automation` | invoice, bill, payment, charge |
| `copywriting` | write copy, ad copy, landing page copy, email copy |
| `email-composer` | write an email, draft a message |
| `firecrawl-scraper` | scrape, crawl, extract from website, research this site |
| `follow-up-nurture` | follow up, nurture leads, chase up, pending leads |
| `invoice-extractor` | extract invoice, read this invoice, invoice data |
| `meeting-notes` | meeting notes, summarise this meeting, action items |
| `pdf` | create a PDF, generate PDF, export as PDF |
| `prompt-engineering` | improve this prompt, write a better prompt |
| `skill-creator` | create a skill, build a skill, new skill |
| `spreadsheet` | spreadsheet, CSV, Excel, Google Sheets, data table |
| `web-designer` | build a website, landing page, design a page |

---

## What's In This Kit

```
My-AI-Brain/
├── CLAUDE.md                  ← Core instructions (auto-loaded every session)
├── README.md                  ← You are here (Option A — Python bot)
├── README-ADVANCED.md         ← Option B — Official Plugin (Bun)
├── Soul.md                    ← AI persona and tone
├── User.md                    ← Who you are
├── Memory.md                  ← Long-term memory
├── agent.md                   ← Operating rules
├── TELEGRAM-SETUP.md          ← Quick Telegram reference
├── shell-aliases.md           ← Useful shortcuts
├── .env.example               ← API keys template
├── .mcp.json                  ← MCP server config
├── context/
│   ├── business-info.md
│   ├── personal-info.md
│   ├── strategy.md
│   └── current-data.md
├── .claude/
│   ├── commands/              ← 8 slash commands
│   └── skills/                ← 49 skills (21 core + 28 Google Workspace)
├── scripts/
│   └── install.sh             ← First-time setup
└── reference/
    ├── integrations-catalog.md
    └── design-guide.md
```

---

## Monthly Cost

| Tool | Cost |
|------|------|
| Claude Pro | ~$30 NZD/mo |
| Composio (optional) | Free tier available |
| Firecrawl (optional) | Free tier: 500 scrapes/mo |
| Everything else | Free |

**No fees to FOUNDR AI. The kit is yours forever.**

---

## Adding More Skills

Drop any `SKILL.md` file into `.claude/skills/[skill-name]/SKILL.md` and your AI picks it up automatically.

To build your own: type `/skill-creator` (or ask Claude to build one for you).

---

## Need Help?

- Workshop support community (link provided at workshop)
- foundrai.co.nz
