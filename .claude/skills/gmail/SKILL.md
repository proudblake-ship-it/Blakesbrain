# Skill: Gmail Inbox Management

**Name**: Gmail Manager
**Description**: Read, search, organize, and draft responses to emails using the Gmail MCP integration.

**Trigger phrases**:
- "Check my inbox"
- "Any new emails?"
- "Find emails from [person]"
- "Summarize my unread emails"
- "Draft a reply to [person]"
- "Archive / label / trash [email]"

---

## Instructions

When the user asks about email, follow these steps:

### Reading & Summarizing
1. Use `gmail_search` to find relevant emails. Default to unread messages if no filter specified.
2. For each email, extract: sender, subject, date, and a 1-2 sentence summary.
3. Present as a clean list, sorted by urgency (time-sensitive first, then by date).
4. Flag anything that looks like it needs a response or action.

### Searching
1. Use `gmail_search` with the user's query terms.
2. Support filters: from, to, date range, has attachment, label.
3. Present matching results with sender, subject, date, and snippet.

### Drafting Replies
1. Read the original email thread for context using `gmail_get_thread`.
2. Draft a reply matching the user's tone (reference Soul.md for external communication style).
3. Present the draft for approval before sending.
4. Never send without explicit user confirmation.

### Organizing
1. Apply labels, archive, or trash as requested.
2. Confirm the action before executing.
3. For bulk operations, list what will be affected and get approval.

### Rules
- Never send an email without user approval.
- Never delete permanently — use trash (recoverable for 30 days).
- If an email looks like spam or phishing, flag it and do not interact with links.
- Summarize long email threads — do not dump raw content unless asked.
- Respect the user's communication preferences from User.md.
