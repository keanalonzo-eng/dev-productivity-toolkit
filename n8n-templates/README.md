# n8n templates

Three workflows for a small business website. Import each `workflow.json` into [n8n](https://n8n.io). They are inactive files: importing one does not publish it, and none of them contain a connected account or an API key.

| Folder | What it does |
| --- | --- |
| [contact-form-to-email-and-sheet](contact-form-to-email-and-sheet/README.md) | Contact form webhook, email to the business, row in a Google Sheet |
| [new-lead-autoreply-draft](new-lead-autoreply-draft/README.md) | New lead webhook, Gmail draft for you to edit and send |
| [weekly-reviews-and-uptime](weekly-reviews-and-uptime/README.md) | Monday summary of one website check and a few Google review snippets |

The Next.js starter in `starters/nextjs-showcase` can post its contact form at the first workflow. Set `contact.formAction` in that starter's `src/data/business.ts` to the webhook URL n8n shows after you activate the workflow.

## Import

1. In n8n, open the workflow menu and choose **Import from File**.
2. Pick the folder's `workflow.json`.
3. Open every node that asks for a credential and connect your own account. The credential id in these files is `null` on purpose.
4. Replace the placeholders named in that folder's README (`owner@example.com`, `REPLACE_WITH_SPREADSHEET_ID`, `REPLACE_WITH_GOOGLE_PLACE_ID`, `https://example.com`, `Your Business Name`).
5. Run the workflow once with a test payload. Activate it only after that execution succeeds.

Node type versions are pinned to a known parameter shape (Webhook 2.1, Set 3.4, Gmail 2.2, Google Sheets 4.5, HTTP Request 4.2, Schedule Trigger 1.2, Code 2, Respond to Webhook 1.1). If your n8n asks you to update a node, review the diff before you save. This repository does not run a live n8n instance. `validate.py` checks the JSON structure only.

```bash
python n8n-templates/validate.py
```

Do not commit a workflow you exported from a working n8n after connecting credentials, and do not paste API keys into the Config node. Header Auth credentials stay in n8n.
