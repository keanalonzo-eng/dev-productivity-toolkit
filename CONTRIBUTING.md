# Contributing

This repository is a small toolkit: `tools/readme-gen`, `starters/nextjs-showcase`, and `n8n-templates`. Issues and pull requests are welcome. Please keep changes honest. Do not add download counts, testimonials, customer logos, or badges for services this repository does not run.

## Setup

- Python 3.10 or newer for readme-gen. On 3.10, `tomli` is installed from the marker in `tools/readme-gen/pyproject.toml`.
- Node.js 20.9 or newer for the Next.js starter.

```bash
python -m pip install -e "./tools/readme-gen[dev]"
python -m pytest tools/readme-gen
python n8n-templates/validate.py

cd starters/nextjs-showcase
npm ci
npm run build
```

`npm ci` needs `package-lock.json`. If you change dependencies, run `npm install` in the starter and commit the lockfile.

## What belongs here

- readme-gen should only describe files it read. If a manifest is missing or invalid, say so. Do not invent scripts.
- The starter's sample business stays obviously fictional. Do not add star ratings, client lists, or a form that pretends to submit.
- n8n workflows stay importable JSON with credential ids set to `null`. Do not commit API keys, OAuth tokens, spreadsheet ids from a real sheet, or an export taken after you connected an account.

## CI

`.github/workflows/ci.yml` runs pytest on Python 3.10 and 3.12, `npm ci` and `npm run build` for the starter, and `n8n-templates/validate.py`. That validator checks JSON shape. It does not execute the workflows in n8n.

## License

By contributing, you agree that your contributions are licensed under the MIT license in `LICENSE`.
