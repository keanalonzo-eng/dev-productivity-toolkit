# dev-productivity-toolkit

Small pieces I use when building websites and automations for small businesses. I am Kean Alonzo, an independent web designer in Bologna. I make sites and the automations around them. This is version 0.1.0 of that toolkit, not a platform: there is no account, no hosted service, and no telemetry.

Three parts:

1. **[readme-gen](tools/readme-gen/README.md)** drafts a `README.md` from the files in a project folder.
2. **[nextjs-showcase](starters/nextjs-showcase/README.md)** is a one-page Next.js site for a small business. The sample copy is fictional. Swap `src/data/business.ts` for a real business.
3. **[n8n templates](n8n-templates/README.md)** are three workflows you import yourself: a contact form, a lead reply saved as a Gmail draft, and a Monday email about the website and a few Google review snippets.

## Quickstart

readme-gen needs Python 3.10 or newer:

```bash
python -m pip install -e "./tools/readme-gen[dev]"
readme-gen path/to/a/project --output /tmp/README.md
```

If `path/to/a/project/README.md` already exists, the command stops unless you pass `--force`.

The starter needs Node.js 20.9 or newer:

```bash
cd starters/nextjs-showcase
npm install
npm run dev
```

Open the URL `next dev` prints. The page is sample content and asks crawlers not to index it.

For the workflows, read [n8n-templates/README.md](n8n-templates/README.md) and import each `workflow.json`. You connect Gmail, Google Sheets, and a Places API key in your own n8n. Those secrets are not in this repository.

## Checks

GitHub Actions (`.github/workflows/ci.yml`) runs:

- `pytest` for readme-gen on Python 3.10 and 3.12
- `npm ci` and `npm run build` for the starter
- `python n8n-templates/validate.py` to confirm the workflow files parse and match the n8n JSON shape

The validator does not start n8n. I have not published a live demo of the starter.

## License

[MIT](LICENSE). Copyright 2026 Kean Alonzo.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
