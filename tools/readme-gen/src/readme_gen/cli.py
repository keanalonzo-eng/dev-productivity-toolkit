"""Command-line entry point for readme-gen."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from readme_gen.render import render_readme
from readme_gen.scan import scan_project


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="readme-gen",
        description=(
            "Draft a README.md from the files in a project folder. "
            "The draft only reports manifests, scripts, and layout it can see."
        ),
    )
    parser.add_argument("path", help="Project directory to scan")
    parser.add_argument(
        "--output",
        "-o",
        help="Where to write the draft (default: PATH/README.md)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite the output file if it already exists",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.path)
    if not root.exists():
        print(f"Path does not exist: {root}", file=sys.stderr)
        return 1
    if not root.is_dir():
        print(f"Path is not a directory: {root}", file=sys.stderr)
        return 1

    output = Path(args.output) if args.output else root / "README.md"
    if output.exists() and output.is_dir():
        print(f"Output path is a directory: {output}", file=sys.stderr)
        return 1
    if output.exists() and not args.force:
        print(
            f"{output} already exists. Re-run with --force to overwrite it.",
            file=sys.stderr,
        )
        return 1
    if not output.parent.exists():
        print(f"Output directory does not exist: {output.parent}", file=sys.stderr)
        return 1

    try:
        info = scan_project(root)
        text = render_readme(info)
        output.write_text(text, encoding="utf-8")
    except OSError as exc:
        print(f"Could not write {output}: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {output}")
    return 0
