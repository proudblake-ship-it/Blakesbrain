# Skill: Meeting Notes & Action Items

**Name**: Meeting Notes Processor
**Description**: Take raw meeting notes, transcripts, or voice-to-text dumps and turn them into structured summaries with clear action items, decisions, and follow-ups.

**Trigger phrases**:
- "Process these meeting notes"
- "Summarize this meeting"
- "Extract action items from..."
- "What did we decide in this meeting?"
- "Turn these notes into something useful"

---

## Instructions

### Input Handling
1. Accept raw text: messy notes, transcript dumps, bullet points, or voice-to-text output.
2. Do not complain about formatting — handle whatever the user provides.
3. If the input is unclear, extract what you can and flag ambiguous items.

### Processing Steps
1. Read the raw input completely.
2. Identify: who was present, what was discussed, what was decided, what needs to happen next.
3. Produce a structured output in the format below.

### Output Format

```markdown
# Meeting Notes — [Topic/Title]
**Date**: [Date]
**Attendees**: [Names]
**Duration**: [if mentioned]

## Summary
[2-4 sentences covering what was discussed and the overall outcome]

## Decisions Made
- [Decision 1]
- [Decision 2]

## Action Items
| # | Action | Owner | Due Date | Status |
|---|--------|-------|----------|--------|
| 1 | [Task] | [Person] | [Date] | Open |
| 2 | [Task] | [Person] | [Date] | Open |

## Key Discussion Points
- **[Topic]**: [What was discussed and any context]
- **[Topic]**: [What was discussed and any context]

## Follow-up Required
- [Any items that need revisiting, pending information, or next meeting topics]

## Raw Notes
[Optionally include the original text collapsed or at the bottom for reference]
```

### Rules
- Every meeting must produce at least one action item. If none are obvious, ask the user what the next step is.
- Action items must have an owner and a due date. If not stated in the notes, ask.
- Decisions should be stated clearly and unambiguously — these go into Memory.md.
- Do not pad the summary. If it was a 5-minute check-in, the summary should be 1-2 sentences.
- Offer to add decisions to Memory.md and action items to the Active Projects table.
- If the meeting references previous commitments, check Memory.md for related items.
- Save meeting notes to a consistent location (suggest `meetings/YYYY-MM-DD-topic.md`).
