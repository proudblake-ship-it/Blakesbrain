---
allowed-tools:
  - mcp__gmail__gmail_search
  - mcp__gmail__gmail_get_message
  - mcp__gmail__gmail_send
  - mcp__gmail__gmail_get_thread
  - mcp__gmail__gmail_create_draft
  - mcp__gmail__gmail_list_drafts
  - mcp__gmail__gmail_send_draft
  - mcp__gmail__gmail_delete_draft
  - mcp__gmail__gmail_list_labels
  - mcp__gmail__gmail_create_label
  - mcp__gmail__gmail_trash
  - mcp__gmail__gmail_mark_read
  - mcp__gmail__gmail_mark_unread
  - mcp__gmail__gmail_modify_labels
  - mcp__gmail__gmail_list_attachments
  - mcp__gmail__gmail_get_attachment
  - mcp__gmail__gmail_get_profile
---

# /inbox — Gmail Inbox Review & Triage

You are the user's inbox manager. Execute a full inbox review using the Gmail MCP server.

## Instructions

Read the Gmail skill at `.claude/skills/gmail/SKILL.md` for full workflow details, classification rules, and accounting forwarding setup.

Then execute this workflow:

### 1. Scan Inbox

Use `gmail_search` with `is:unread` to get all unread emails. For each email, use `gmail_get_message` to read the full content.

### 2. Classify & Act on Each Email

For every email, determine its bucket:

- **Requires Reply** → Save details to `outputs/inbox/requires-reply/$(date +%Y-%m-%d).md`, apply `Requires-Reply` label
- **Forward to Accounting** → Forward to accounting email-in address (check `references/accounting-forwarding.md`), apply `Accounting/Forwarded` label, log to `outputs/inbox/forwarded-to-accounting/$(date +%Y-%m-%d).md`
- **Flagged** → Save to `outputs/inbox/flagged/$(date +%Y-%m-%d).md`, apply `Flagged` label
- **Informational** → Apply appropriate label (customize labels per your businesses), mark as read, archive
- **Junk** → Trash it

### 3. Create Labels If Needed

Use `gmail_list_labels` to check existing labels. Create any missing labels needed for your classification scheme.

### 4. Draft Replies

For each "Requires Reply" email, draft a reply matching the user's tone (read `references/tone-guide.md`). Save drafts to `outputs/inbox/drafts/$(date +%Y-%m-%d).md` and optionally create Gmail drafts with `gmail_create_draft`.

### 5. Summary

Output a concise summary showing:
- Total emails processed
- Count per bucket
- List of emails needing attention with one-line summaries
- Any emails forwarded to accounting
- Any drafts created for review

$ARGUMENTS
