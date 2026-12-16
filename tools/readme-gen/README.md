# readme-gen

A Python 3.10+ command that drafts a `README.md` from the files already in a project folder. It reports manifests, recognized frameworks, scripts, and a short layout. It does not invent a product description, a license, or commands that are not implied by those files.

It is part of [dev-productivity-toolkit](https://github.com/keanalonzo-eng/dev-productivity-toolkit).

## Install

From this directory:

```bash
python -m pip install -e ".[dev]"
```

The package has no runtime dependencies on Python 3.11 and newer. Python 3.10 uses `tomli` to read TOML, which the `pyproject.toml` marker installs.

## Use

```bash
readme-gen PATH [--output FILE] [--force]
```

- `PATH` is the project directory to scan.
- `--output` writes the draft somewhere other than `PATH/README.md`. Relative paths are relative to the current working directory.
- `--force` overwrites an existing output file. Without it, an existing file is left untouched and the command exits with status 1.

```bash
readme-gen . --output /tmp/README.draft.md
```

What it looks at:

- `package.json` (name, description, `engines.node`, scripts, and framework packages such as Next.js, Astro, Nuxt, SvelteKit, Vue, Express, Fastify, Vite, React) and the lockfile (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `bun.lock`)
- `pyproject.toml` and `requirements.txt`
- `go.mod`, `Cargo.toml`, `composer.json`, `Gemfile`, Maven/Gradle files, and a nearby `.csproj`
- `Makefile` targets, `Dockerfile`, and `LICENSE` / `COPYING`
- Top-level files and one extra level inside common source directories (`src`, `app`, `tests`, and a few others)

`node_modules`, `.git`, virtualenvs, and build output are not listed.

The draft tells you when a description or a license was not found. Edit it. The closing line points back here so you can tell a generated file from one you wrote; delete that line when you edit.

## Tests

```bash
python -m pytest
```

## License

MIT. See the repository `LICENSE`.
