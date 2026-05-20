# Ingest MBS Context

Scan `/Users/blakeproud/Desktop/MBS Context/` for new or updated files and add any new information into the brain's context files.

## Step 1 — Install dependencies

```
pip3 install python-docx pandas openpyxl 2>/dev/null
```

## Step 2 — Check what's already been ingested

Read `/Users/blakeproud/Desktop/Blakes AIOS Brain/memory/mbs-context-ingest-log.md` to see what files have already been processed. If this file doesn't exist, assume only these files have been ingested:
- MBS Internal Trainig Doc.docx
- Competitor summary - Autex (002).docx
- ACS - Architectural Ceiling Systems Product Training.docx
- MBS Traning Doc - AMF Ceilings - Heradesign.docx
- MBS Traning Doc - Kingspan.docx
- Updated Contacts List.csv (QLD)
- Copy of MBS Internal Product Comparison.xlsx
- Customer List for New Account Apps.xlsx
- AFL FIXTURE 2025 - SEAT ALLOCATION.xlsx
- MBS Architectural VIC Letterhead.docx
- MBS Architectural QLD Letterhead.docx
- MBS KRA TEMPLATE.docx
- Contacts Mail chimp.xlsx (VIC)

## Step 3 — Find new files

Run:
```
find "/Users/blakeproud/Desktop/MBS Context" -type f ! -name ".DS_Store" ! -name "*.mp4" ! -name "*.DS_Store" | sort
```

Compare against the ingest log. Identify files NOT yet processed.

Prioritise in this order:
1. `4. ESTIMATING & PRICE LISTS/` — price lists, rate cards
2. `17. EMAIL TEMPLATES/` — sales/follow-up email templates
3. `14. TECHNICAL & SPECIFICATION/` — technical docs, specs
4. `5. MBS GROUP MARKETING/` — marketing materials
5. `6. MBS GROUP TECHNICAL/` — technical drawings, installation guides
6. `16.TRAINING/` — any new training materials
7. `1. ADMIN/` — any new admin files
8. `2. PROJECTS/` — check for quote files (.xlsx) in project subfolders (read small ones <300kb only)

## Step 4 — Read new files

For `.docx` files:
```python
import docx
doc = docx.Document("/path/to/file.docx")
text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
print(text)
```

For `.xlsx`/`.csv` files:
```python
import pandas as pd
# Excel:
xl = pd.ExcelFile("/path/to/file.xlsx")
for sheet in xl.sheet_names:
    df = xl.parse(sheet)
    print(f"\n=== {sheet} ===")
    print(df.to_string(max_rows=40))
# CSV:
df = pd.read_csv("/path/to/file.csv")
print(df.to_string(max_rows=40))
```

For `.pdf` files — log filename only (cannot read directly). Skip.

Skip any file larger than 1MB.

## Step 5 — Update brain context files

**Always read the existing file before writing. Append only — never overwrite existing content.**

Update these files at `/Users/blakeproud/Desktop/Blakes AIOS Brain/context/`:

- `products.md` — new products, brands, specs, pricing, competitor comparisons
- `current-data.md` — updated project list, pricing data, pipeline info
- `competitor-positioning.md` — named competitors with specific intelligence
- `business-info.md` — company details, formal names, addresses, team info

Also update `/Users/blakeproud/Desktop/Blakes AIOS Brain/Memory.md` with any durable facts.

## Step 6 — Update ingest log

Write or append to `/Users/blakeproud/Desktop/Blakes AIOS Brain/memory/mbs-context-ingest-log.md`:

```markdown
## [DATE TIME] — Ingest Run

Files processed:
- [filename] — [one-line summary of what was found]

Files skipped (PDF/too large/empty):
- [filename] — [reason]

Key new information:
- [bullet points]
```

## Step 7 — Log to daily session file

Append a timestamped entry to today's session log at `/Users/blakeproud/Desktop/Blakes AIOS Brain/memory/YYYY-MM-DD.md`.

## Rules

- Never guess or invent data — use [TODO] for unknowns
- Keep MBS Apollo proprietary products clearly separated from distributed brands
- Be specific: real product names, real prices, real project names, real contact names
- If a folder is empty or files appear incomplete (very small), note and skip
- Do not re-read files already in the ingest log
