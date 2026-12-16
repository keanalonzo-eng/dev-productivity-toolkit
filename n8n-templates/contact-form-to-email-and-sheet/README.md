# Website contact form to email and sheet

A `POST` to the webhook path `contact-form` emails the business and appends a row to a Google Sheet. When both of those finish, the webhook responds with a short HTML page: "Thanks. The form was received."

If Gmail or Sheets fails, that page is not sent. Check the execution before you point a live form at the workflow.

## What you connect

Nothing in `workflow.json` is a real credential. After import:

1. Connect **Email the business** to your Gmail account (OAuth2).
2. In **Normalize message**, change `notifyEmail` from `owner@example.com` to the inbox that should receive messages. `owner@example.com` is not a mailbox.
3. Create a spreadsheet with a tab named `Leads` and a header row: `received_at`, `name`, `email`, `phone`, `message`.
4. Connect **Append lead row** to your Google account and replace `REPLACE_WITH_SPREADSHEET_ID` with the id in the spreadsheet URL (`/d/<id>/edit`).
5. The Gmail node is set to skip n8n's automatic "sent with n8n" line. Reply-To is the address the visitor typed.

## Payload

An HTML form can post normal fields named `name`, `email`, `phone`, and `message`. JSON works too:

```json
{
  "name": "Ada",
  "email": "ada@example.com",
  "phone": "+39 051 000000",
  "message": "Hello"
}
```

n8n puts that object on `body`. The production URL looks like `https://<your-n8n>/webhook/contact-form` and is shown on the webhook node. The test URL works only while the editor is listening.

The starter at `starters/nextjs-showcase` posts those four field names when `contact.formAction` is set to that URL.

## What this does not do

It does not filter spam, store the message anywhere except the email and the sheet, or send a reply to the visitor. The lead-draft workflow is a separate file if you want a draft you can edit.
