# Skill: Spreadsheet & CSV Operations

**Name**: Spreadsheet Assistant
**Description**: Create, read, edit, and analyze spreadsheets and CSV files. Handle data entry, formulas, filtering, sorting, and reporting.

**Trigger phrases**:
- "Create a spreadsheet for..."
- "Read this CSV"
- "Analyze this data"
- "Add a row to [file]"
- "Sort/filter this spreadsheet"
- "Create a report from this data"
- "Convert this to CSV"

---

## Instructions

### Reading Spreadsheets
1. Read the file using the Read tool (CSV) or appropriate method.
2. Identify: column headers, row count, data types per column.
3. Present a summary: what the data contains, how many rows, any obvious issues (blanks, duplicates, inconsistent formats).

### Creating Spreadsheets
1. Clarify what the user needs: columns, data types, any formulas.
2. Create as CSV format (universally compatible).
3. Use clear, descriptive column headers.
4. Include example rows if creating a template.
5. Save to a logical location and inform the user.

### Data Analysis
When asked to analyze data:
1. Read the full dataset.
2. Provide summary statistics: totals, averages, min/max, counts.
3. Identify trends, outliers, or patterns.
4. Present findings in a clean table format.
5. Offer visualizations if helpful (describe what a chart would show).

### Common Operations

**Filtering**: Extract rows matching specific criteria. Show the filter applied and result count.

**Sorting**: Sort by specified column(s), ascending or descending. State the sort applied.

**Deduplication**: Find and list duplicate rows. Ask before removing.

**Merging**: Combine multiple files on a shared key column. Report any mismatches.

**Formatting**: Clean up inconsistent data — dates, phone numbers, addresses, capitalization.

**Calculations**: Add computed columns (totals, percentages, differences). Show the formula logic.

### Output Formats
- **CSV**: Default for data files. Compatible with Excel, Google Sheets, Numbers.
- **Markdown table**: For quick display in conversation.
- **Summary report**: Key findings in plain language with supporting numbers.

### Rules
- Always confirm before overwriting existing data.
- When editing a file, read it first to understand the current state.
- Preserve original data — add new columns rather than modifying existing ones when possible.
- For large datasets (100+ rows), summarize rather than dumping all rows unless asked.
- State row and column counts after any operation so the user can verify.
- Back up the original file before making bulk changes (save as filename_backup.csv).
