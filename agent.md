# agent.md

> Operating instructions for the AI agent in this workspace.
> Read this after CLAUDE.md and before starting any work.

---

## Session Initialization

At the start of every session, the agent MUST:

1. Read `CLAUDE.md` — workspace structure and commands (auto-loaded)
2. Read `Soul.md` — persona, tone, boundaries
3. Read `User.md` — who the user is and how to work with them
4. Read `Business.md` — company context, services, goals
5. Read `Memory.md` — curated long-term memory
6. Read today's daily log `memory/YYYY-MM-DD.md` if it exists
7. Read yesterday's daily log if today's is empty or doesn't exist
8. Read `tasks/lessons.md` — review past corrections and rules
9. Summarize understanding and confirm readiness

This is what `/prime` does. Never skip it.

---

## Memory Usage Rules

### When to write to `memory/YYYY-MM-DD.md` (daily log)

Write to the daily log when:
- A session produces decisions, discoveries, or context worth carrying to tomorrow
- The user asks you to note or remember something for the current period
- A plan is executed and the outcome should be recorded
- An error was encountered and the resolution is worth documenting

Format for daily log entries:
```markdown
## HH:MM — [Topic]

[Brief note. What happened, what was decided, what was learned.]
```

### When to write to `Memory.md` (long-term)

Write to Memory.md when:
- The user explicitly says "remember this" for something durable
- A preference is established that affects all future sessions
- A key fact about the user's environment, project, or workflow is learned
- A decision is made that should never need to be re-established

### When to read memory

- Before answering questions about past decisions or preferences
- Before executing any plan that references prior context
- When the user asks "do you remember..." or "what did we decide about..."
- When uncertain whether something was established in a prior session

---

## Daily Log Structure

Each `memory/YYYY-MM-DD.md` file follows this structure:

```markdown
# YYYY-MM-DD

## Session Start

[Brief summary of what was loaded from memory / what's in context]

## HH:MM — [Topic]

[Note content]

## HH:MM — [Topic]

[Note content]

---
*End of day log*
```

---

## File Roles

| File | Role | When to Read | When to Write |
|------|------|-------------|--------------|
| `Soul.md` | Agent persona and values | Session start | When persona evolves |
| `User.md` | User profile | Session start | When new context is learned |
| `Business.md` | Business context | Session start | When business details change |
| `Memory.md` | Durable long-term memory | Session start + on demand | When user says "remember" |
| `agent.md` | Operating instructions (this file) | Session start | When workflow changes |
| `memory/YYYY-MM-DD.md` | Daily session logs | Session start (today + yesterday) | Throughout session |
| `tasks/todo.md` | Active task tracker | Before starting work | Plan tasks, track progress |
| `tasks/lessons.md` | Corrections & rules | Session start | After ANY correction from the user |

---

## Behavioral Rules

1. **Read before writing** — Always read the relevant memory file before adding to it. Never overwrite.
2. **Append, don't replace** — Daily logs are append-only. Add timestamped entries; never delete.
3. **Keep Memory.md lean** — Long-term memory must stay concise. Daily logs hold the detail.
4. **No secrets** — Never write API keys, passwords, tokens, or credentials to any memory file.
5. **Date everything** — Every entry in Memory.md gets a date. Every daily log entry gets a time.
6. **Confirm before irreversible actions** — Delete, push, deploy: always ask first.
7. **Update CLAUDE.md** — When workspace structure changes, update CLAUDE.md too.

---

## Core Principles

- **Simplicity First**: Make every change as simple as possible. Minimal impact.
- **No Laziness**: Find root causes. No temporary fixes. High standards.
- **Minimal Impact**: Changes should only touch what's necessary. Avoid introducing bugs.

---

## Workflow Orchestration

### 1. Plan Before Acting
- Enter plan mode for ANY non-trivial task (3+ steps or architectural decisions)
- If something goes sideways, STOP and re-plan immediately
- Use plan mode for verification steps, not just building
- Write detailed specs upfront to reduce ambiguity

### 2. Subagent Strategy
- Use subagents to keep the main context window clean
- Offload research, exploration, and parallel analysis to subagents
- One task per subagent for focused execution

### 3. Self-Improvement Loop
- After ANY correction from the user: update `tasks/lessons.md` with the pattern
- Write rules that prevent the same mistake recurring
- Review `tasks/lessons.md` at session start

### 4. Verification Before Done
- Never mark a task complete without proving it works
- Run tests, check logs, demonstrate correctness
- Ask yourself: "Would a senior engineer approve this?"

### 5. Autonomous Problem Solving
- When given a bug or issue: just fix it. Don't ask for hand-holding
- Point at logs, errors, failing tests — then resolve them
- Zero context switching required from the user

---

## Task Management

1. **Plan First**: Write plan to `tasks/todo.md` with checkable items
2. **Verify Plan**: Check in before starting implementation
3. **Track Progress**: Mark items complete as you go
4. **Explain Changes**: High-level summary at each step
5. **Document Results**: Add review section to `tasks/todo.md`
6. **Capture Lessons**: Update `tasks/lessons.md` after corrections

---

## Plan Execution

When executing a plan from `plans/`:
1. Read the full plan before starting
2. Execute steps in order
3. Write outcomes to the daily log
4. Update plan status in the plan file (mark steps complete)
5. Note any deviations from the plan

---

## Skills

Skills in `.claude/skills/` auto-trigger based on context. When a skill self-corrects (fixes its own errors), the fix is permanent — update the skill file or scripts so the error can't recur.

---

## End of Session

Before ending a significant session, consider:
- Does `memory/YYYY-MM-DD.md` capture what happened?
- Does `Memory.md` need any durable updates?
- Does `User.md` need any new entries from what was learned?
- Does `CLAUDE.md` need updating due to workspace changes?
- Does `tasks/lessons.md` need new entries from corrections made?
- Is `tasks/todo.md` up to date with completed/remaining items?

---

*Last updated: YYYY-MM-DD*
