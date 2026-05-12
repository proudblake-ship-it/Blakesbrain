# Skill: PDF Creation & Manipulation

**Name**: PDF Creator
**Description**: Create professional PDF documents — proposals, reports, contracts, one-pagers, and more. Also read and summarize existing PDFs.

**Trigger phrases**:
- "Create a PDF for..."
- "Make a proposal document"
- "Generate a report as PDF"
- "Read this PDF and summarize it"
- "Create a one-pager for..."
- "Make a contract template"

---

## Instructions

### Creating PDFs
1. Ask the user what type of document they need (proposal, report, contract, one-pager, letter).
2. Gather required content: title, sections, data, branding requirements.
3. Build the document as an HTML file with print-optimized CSS.
4. Use `@media print` styles for clean PDF output.

### Document Structure (HTML-to-PDF)

```html
<!-- Base structure for all PDF documents -->
<html>
<head>
  <style>
    @page { margin: 2cm; size: A4; }
    body { font-family: 'Inter', Arial, sans-serif; color: #111; line-height: 1.6; }
    h1 { font-size: 24px; margin-bottom: 8px; }
    h2 { font-size: 18px; margin-top: 24px; }
    table { width: 100%; border-collapse: collapse; }
    td, th { padding: 8px 12px; border-bottom: 1px solid #ddd; text-align: left; }
    .header { border-bottom: 2px solid #111; padding-bottom: 16px; margin-bottom: 24px; }
    .footer { margin-top: 40px; font-size: 12px; color: #666; }
  </style>
</head>
<body>...</body>
</html>
```

### Document Types

**Proposal**: Cover page with business name and client name. Executive summary. Scope of work. Pricing table. Timeline. Terms. Signature block.

**Report**: Title, date, author. Executive summary. Sections with data/charts. Conclusions and recommendations.

**Contract**: Parties, effective date. Scope of services. Payment terms. Duration and termination. Liability. Signatures.

**One-pager**: Business name and logo placeholder. Value proposition. Key services (3-4 max). Social proof. Contact info and CTA.

**Letter**: Date, recipient address, greeting, body, sign-off, sender details.

### Reading PDFs
1. Use the Read tool to access the PDF content.
2. Summarize key points, extracting: purpose, key data, action items, dates.
3. For long documents (10+ pages), read in sections using the `pages` parameter.
4. Present a structured summary, not a wall of text.

### Rules
- Always reference `context/business-info.md` for brand details when creating business documents.
- Use clean, professional formatting. No decorative elements unless requested.
- Save all generated documents to a sensible location and tell the user where.
- For documents requiring signatures, include signature lines with "Date: ___" fields.
- Present a preview (describe the layout) before generating the final file.
