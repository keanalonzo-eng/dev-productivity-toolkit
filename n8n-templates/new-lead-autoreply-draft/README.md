# New lead to Gmail draft

A `POST` to the webhook path `new-lead` creates a **draft** in Gmail addressed to the lead. It does not send the email. You open Drafts, edit the text, and send it yourself.

The webhook responds with `{ "ok": true, "draft": true }` only after Gmail has created the draft.

## What you connect

1. Connect **Create Gmail draft** to your Gmail account.
2. Edit **Business name**. The default text is `Your Business Name`, and that string is what the draft uses.

## Payload

```json
{
  "name": "Ada",
  "email": "ada@example.com",
  "message": "Can you come by next week?"
}
```

```bash
curl -X POST "https://<your-n8n>/webhook-test/new-lead" \
  -H "content-type: application/json" \
  -d '{"name":"Ada","email":"ada@example.com","message":"Can you come by next week?"}'
```

Use the test URL while the editor is listening, and the production URL (`/webhook/new-lead`) after you activate the workflow.

The draft body thanks the person and quotes their message. The sentence "I will reply personally" is part of that draft, so change it if it is not what you want to send. Nothing is sent until you send the draft from Gmail.

## What this does not do

It does not send mail, write a spreadsheet, or check that the address is real. A missing `email` still tries to create a draft and will fail in Gmail.
