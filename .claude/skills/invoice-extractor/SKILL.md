# Skill: Invoice & Receipt Extractor

**Name**: Invoice Extractor
**Description**: Parse PDF invoices, receipts, and bills. Extract key data into structured formats for bookkeeping, expense tracking, or data entry.

**Trigger phrases**:
- "Extract data from this invoice"
- "Parse this receipt"
- "What does this bill say?"
- "Summarize this invoice"
- "Add this to my expenses"

---

## Instructions

### Extraction Process
1. Read the PDF file using the Read tool.
2. Extract the following fields (where present):

| Field | Description |
|-------|-------------|
| Vendor/Supplier | Who sent the invoice |
| Invoice Number | Reference number |
| Invoice Date | Date issued |
| Due Date | Payment deadline |
| Line Items | Description, quantity, unit price, total for each item |
| Subtotal | Before tax |
| Tax (GST/VAT) | Tax amount and rate |
| Total | Final amount due |
| Payment Terms | Net 7, Net 30, etc. |
| Bank Details | Account number for payment |
| PO Number | Purchase order reference if present |

3. Present the extracted data in a clean table format.
4. Flag any fields that could not be found or seem incorrect.

### Output Formats

**Summary**: Quick overview — vendor, total, due date, and whether it needs action.

**Table**: Full structured extraction of all fields.

**CSV row**: Single row formatted for pasting into a spreadsheet:
```
Date, Vendor, Invoice #, Description, Subtotal, Tax, Total, Due Date, Status
```

**Accounting entry**: Formatted for entry into Xero, QuickBooks, or MYOB (ask which system the user uses).

### Batch Processing
When given multiple invoices:
1. Process each one individually.
2. Present a summary table of all invoices.
3. Calculate totals: total amount, total tax, count of invoices.
4. Flag any that are overdue based on today's date.

### Rules
- Always state amounts with currency symbol.
- If tax rate is ambiguous, ask the user to confirm (e.g., "Is this 15% GST?").
- Never assume payment has been made — only extract what the document states.
- If the PDF is unreadable or corrupted, tell the user clearly rather than guessing.
- For handwritten or photographed receipts, note any fields where confidence is low.
