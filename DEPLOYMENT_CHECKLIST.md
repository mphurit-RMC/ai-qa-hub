# Production readiness checklist

- Choose hosting provider and data region.
- Confirm whether uploaded files may be processed by OpenAI, Anthropic, and Google.
- Review current provider API data-use, retention, and contractual terms.
- Set up authentication/SSO and role-based access.
- Use managed secrets; never commit .env or API keys.
- Configure encryption, upload limits, retention, and deletion.
- Add malware scanning, OCR, and robust spreadsheet formula/value inspection.
- Add retries, rate limits, token/cost budgets, and model fallback.
- Test using synthetic/non-confidential documents.
- Require human approval before distributing edited outputs.

## MVP limitations
Scanned PDFs require OCR. XLSX extraction reads displayed/cached cell values; it does not calculate formulas. Charts, embedded objects, macros, and complex formatting are not fully audited. The app does not yet have durable audit-log storage.