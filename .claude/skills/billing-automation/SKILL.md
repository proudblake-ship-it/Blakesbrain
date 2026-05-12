# Skill: Billing & Invoicing Automation

**Name**: Billing Automation
**Description**: Create invoices, track payments, send reminders for overdue accounts, and manage recurring billing. Integrates with Stripe MCP when connected.

**Trigger phrases**:
- "Create an invoice for..."
- "Who hasn't paid?"
- "Send a payment reminder to..."
- "Set up recurring billing for..."
- "What's my outstanding balance?"
- "Chase up overdue invoices"

---

## Instructions

### Creating Invoices
1. Gather required information:
   - Client name and contact details
   - Line items: description, quantity, unit price
   - Tax rate (default to local rate, e.g., 15% GST — confirm with user)
   - Payment terms (default: 7 days)
   - Invoice number (check existing invoices for the next sequential number)
2. Generate an invoice as a clean HTML document (use the PDF skill format).
3. Include: business name, business details, client details, invoice number, date, due date, line items, subtotal, tax, total, payment instructions/bank details.
4. Save to `invoices/[client-slug]-[invoice-number].html`.
5. Present for user approval before sending.

### Tracking Payments
1. Read `context/current-data.md` for outstanding invoice data.
2. Present a summary table: client, invoice number, amount, due date, days overdue.
3. Sort by days overdue (most overdue first).
4. Calculate total outstanding and total overdue amounts.

### Payment Reminders
When asked to chase overdue invoices:
1. Identify overdue invoices from tracking data.
2. Draft a polite but clear reminder email for each (use the email-composer skill tone).
3. Escalation tiers:
   - **1-7 days overdue**: Friendly reminder. "Just a quick reminder that invoice #X is due."
   - **8-14 days overdue**: Firm follow-up. "Following up on invoice #X which is now overdue."
   - **15-30 days overdue**: Direct. "Invoice #X is now [X] days overdue. Please arrange payment by [date]."
   - **30+ days overdue**: Final notice. "This is a final reminder for invoice #X. If payment is not received by [date], we will need to [discuss next steps]."
4. Present all drafts for approval before sending.

### Recurring Billing
If Stripe MCP is connected:
1. Check if the client has an existing Stripe customer record.
2. Set up a recurring subscription or invoice schedule as requested.
3. Confirm the amount, frequency, and start date with the user.

If Stripe is not connected:
1. Create a recurring billing schedule as a tracking document.
2. Set reminders for manual invoice creation on the billing dates.

### Reporting
When asked for billing summaries:
- Total invoiced this month/quarter/year
- Total collected vs. outstanding
- Average days to payment
- Clients with repeated late payments (flag for review)

### Rules
- Never send an invoice or reminder without user approval.
- Always include payment instructions (bank account, Stripe link, etc.).
- Tax calculations must be accurate — confirm the rate before generating.
- Keep invoice numbering sequential and consistent.
- Update `context/current-data.md` when invoices are created or paid.
- For disputed invoices, flag for the user rather than responding automatically.
