from pathlib import Path

from readme_gen.render import render_readme
from readme_gen.scan import scan_project


def _write_next_app(tmp_path: Path, lock: str = "package-lock.json") -> None:
    (tmp_path / "package.json").write_text(
        """
        {
          "name": "cafe-site",
          "description": "A one-page site for a cafe.",
          "scripts": {"dev": "next dev", "build": "next build"},
          "dependencies": {"next": "16.5.2", "react": "19.3.1"}
        }
        """,
        encoding="utf-8",
    )
    (tmp_path / lock).write_text("{}", encoding="utf-8")


def test_draft_reports_found_scripts_and_does_not_invent_claims(tmp_path: Path) -> None:
    _write_next_app(tmp_path)
    text = render_readme(scan_project(tmp_path))

    assert text.startswith("# cafe-site\n")
    assert "A one-page site for a cafe." in text
    assert "Next.js" in text
    assert "npm (`package-lock.json`)" in text
    assert "npm run dev" in text
    assert "npm run build" in text
    assert "| `dev` | `next dev` |" in text
    assert "pytest" not in text
    assert "shields.io" not in text
    assert "🚀" not in text
    assert "stars" not in text.lower()
    assert "No description was found" not in text


def test_pnpm_commands_follow_the_lockfile(tmp_path: Path) -> None:
    _write_next_app(tmp_path, lock="pnpm-lock.yaml")
    text = render_readme(scan_project(tmp_path))
    assert "pnpm install" in text
    assert "pnpm dev" in text
    assert "\nnpm install\n" not in text
    assert not text.startswith("npm install")


def test_unknown_folder_stays_quiet(tmp_path: Path) -> None:
    text = render_readme(scan_project(tmp_path))
    assert "No language or framework manifest was recognized" in text
    assert "No scripts were found" in text
    assert "No license file was found" in text
    assert "No description was found" in text


def test_script_pipes_are_escaped_in_the_table(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text(
        '{"name": "pipes", "scripts": {"lint": "echo a|b"}}',
        encoding="utf-8",
    )
    text = render_readme(scan_project(tmp_path))
    assert "`echo a\\|b`" in text


def test_python_editable_and_requirements_are_separate(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname = "demo"\nrequires-python = ">=3.10"\n',
        encoding="utf-8",
    )
    (tmp_path / "requirements.txt").write_text("requests\n", encoding="utf-8")
    text = render_readme(scan_project(tmp_path))
    assert 'python -m pip install -e .' in text
    assert "python -m pip install -r requirements.txt" in text
    assert "Python >=3.10" in text


def test_go_version_is_quoted_from_the_mod_file(tmp_path: Path) -> None:
    (tmp_path / "go.mod").write_text("module example.com/demo\n\ngo 1.22.5\n", encoding="utf-8")
    text = render_readme(scan_project(tmp_path))
    assert "Go 1.22.5, from `go.mod`." in text
    assert "go build ./..." in text
