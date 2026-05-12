---
name: follow-up-nurture
description: Send context-aware follow-up emails to pending leads. Use when nudging leads, following up on sales conversations, re-engaging prospects, or the user says "follow up", "nurture leads", "chase up", "send follow-ups", "check on pending leads".
allowed-tools: Read, Grep, Glob, Bash, mcp__gmail__gmail_search, mcp__gmail__gmail_get_message, mcp__gmail__gmail_get_thread, mcp__gmail__gmail_send, mcp__gmail__gmail_create_draft
---

# Follow-Up Nurture — Context-Aware Lead Nudge

Go through leads marked "pending", pull prior email history, research context, and send personalized follow-up emails in [YOUR_NAME]'s voice.

## Context

Used for outbound sales — following up with prospects who've shown interest in your products or services. Also useful for supplier/partner follow-ups.

## Inputs

- **Lead database**: `data/leads_database.json` — leads with status, email history, notes
- **Tone**: Read `references/tone-guide.md` for [YOUR_NAME]'s voice. Default: casual, direct, helpful. Never salesy.

## Process

### Step 1: Load Pending Leads

```shell
python3 ".claude/skills/follow-up-nurture/scripts/follow_up_nurture.py" --list-pending
```

Shows all leads with `status: "pending"` from `data/leads_database.json`.

**Alternative (MCP):** If no script exists yet, use `gmail_search` to find threads with pending leads by searching for their email addresses.

### Step 2: For Each Pending Lead

1. **Pull email history** — read the `email_history` array, or use `gmail_search` + `gmail_get_thread` to pull the conversation
2. **Identify context gaps** — if the lead mentioned something specific (a project, a tool, a problem), do a quick web search if needed
3. **Write follow-up** — short, context-aware email that:
   - References something specific from last conversation
   - Adds value (a relevant insight, resource, or observation)
   - Has a soft CTA (no "schedule a call" unless they asked)
   - Is 3-5 sentences max

### Step 3: Generate & Review

Present each draft to the user for review before sending. Use `gmail_create_draft` to save drafts in Gmail, or `gmail_send` to send directly if the user approves.

### Step 4: Log

Log sent follow-ups back to `data/leads_database.json` and to `outputs/follow-ups/YYYY-MM-DD.md`.

## Tone Guide

Keep it short and low-effort. These are check-ins, not pitches. Match the tone of the original thread.

### Templates (pick based on prior thread tone)

**Casual:**
```
hey {name}, circling back on {topic}. let me know if you've got any questions?

- [YOUR_NAME]
```

**Slightly formal:**
```
Hey {Name},

Just checking in on {topic}. How are things going? Let me know if you need anything.

Cheers,
[YOUR_NAME]
```

**Warm/friendly:**
```
Hi {Name} — hope you've had a good week. Checking in on {topic}. Let me know where things are at.

Cheers,
[YOUR_NAME]
```

**General relationship (no specific topic):**
```
Hi {Name}. How are things going? Just checking in on {topic}. Let me know if I can help at all.

Cheers,
[YOUR_NAME]
```

**Following up on a deliverable:**
```
Hey {Name}. Just following up — I know it's been a few days since I sent over that {deliverable}. Let me know if you've got any questions or want to jump on a call.

Cheers,
[YOUR_NAME]
```

### Tone Rules

- No "I hope this email finds you well" — ever
- No exclamation marks
- Reference the specific thing discussed, not generic "our services"
- 2-3 sentences max. These are nudges, not essays
- Match the formality level of the existing thread
- Use your natural sign-off (e.g., "Cheers", "Thanks", "Best")

## Skip Rules

- **No prior emails**: Skip, flag as "needs intro email"
- **Lead replied < 48h ago**: Skip, they're already engaged
- **Lead marked "closed" or "lost"**: Skip entirely
- **Research fails**: Write without research, note the gap

## Successive Run Behavior

Designed to run regularly. Each follow-up must be different from the last:
- Reads full email history including prior follow-ups
- Picks different template/phrasing to avoid repetition
- Never sends "circling back on the proposal" twice in a row

## Reference Files

- **`references/tone-guide.md`** — Detailed tone examples and edge cases

## First-Run Setup

Before first use:
1. Create `data/leads_database.json` with lead records (or import from a spreadsheet)
2. Ensure Gmail MCP server is authenticated
3. Optionally install script deps: `pip install python-dotenv`

## File Outputs

- `data/leads_database.json` — updated with sent follow-up history
- `outputs/follow-ups/YYYY-MM-DD.md` — log of follow-ups sent
