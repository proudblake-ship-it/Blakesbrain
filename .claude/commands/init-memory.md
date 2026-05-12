# Init Memory

> Bootstrap your AI brain's memory system from the OpenClaw reference architecture.
> Run this once after cloning OpenClaw into your workspace.

## Steps

1. Check that the OpenClaw repository has been cloned to `./openclaw` in the current workspace.
   - If not found, run: `git clone https://github.com/openclaw/openclaw.git`

2. Study the OpenClaw memory system:
   - Read `./openclaw/Memory.md` (or equivalent memory files in the repo)
   - Read `./openclaw/Soul.md` if it exists
   - Look at `./openclaw/memory/` folder structure for how daily logs are stored
   - Read `./openclaw/agent.md` or equivalent operating instructions

3. Build a custom memory system in the current workspace:
   - **Soul.md** — The AI's identity, tone, values, and operating principles. Professional, direct, minimal.
   - **User.md** — Who the user is. Their role, business, preferences, working style, goals. Leave `[PLACEHOLDER]` sections for them to fill in.
   - **Memory.md** — Long-term memory file. Captures decisions, facts, preferences, and context across sessions. Start with the key structure but leave it ready for the user to populate.
   - **agent.md** — Operating rules for the agent. How to read/write memory, when to update files, session workflow.

4. Create the `memory/` folder for daily session logs:
   - Create `memory/` directory
   - Add a `memory/.gitkeep` placeholder
   - Today's date file: `memory/YYYY-MM-DD.md` (with today's actual date)

5. Create the SQLite memory database:
   - Run: `python3 -c "import sqlite3; conn = sqlite3.connect('memory.db'); conn.execute('CREATE VIRTUAL TABLE IF NOT EXISTS memory_fts USING fts5(date, content, file)'); conn.commit(); conn.close(); print('memory.db created')"`

6. After everything is created, provide a summary:
   - List what was created
   - What each file does
   - What the user needs to fill in before running `/prime`

## Notes

- Do NOT overwrite existing Soul.md, User.md, or Memory.md if they already have real content
- If OpenClaw is not cloned, clone it first then proceed
- The goal is to produce a system structurally similar to OpenClaw but tailored for a small business owner
- Keep all files concise — aim for quality over quantity
