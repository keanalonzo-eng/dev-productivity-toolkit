from pathlib import Path

from readme_gen.scan import scan_project


def test_detects_nextjs_typescript_scripts_and_npm(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text(
        """
        {
          "name": "cafe-site",
          "description": "A one-page site for a cafe.",
          "engines": {"node": ">=20.9"},
          "scripts": {"dev": "next dev", "build": "next build", "lint": "echo a|b"},
          "dependencies": {"next": "16.5.2", "react": "19.3.1"},
          "devDependencies": {"typescript": "5.7.0"}
        }
        """,
        encoding="utf-8",
    )
    (tmp_path / "package-lock.json").write_text("{}", encoding="utf-8")
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "app").mkdir()
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "next").mkdir()
    (tmp_path / ".git").mkdir()

    info = scan_project(tmp_path)

    assert info.name == "cafe-site"
    assert info.description == "A one-page site for a cafe."
    assert info.languages == ("TypeScript",)
    assert info.frameworks == ("Next.js",)
    assert "React" not in info.frameworks
    assert info.node_manager == "npm"
    assert info.node_engines == ">=20.9"
    assert [script.name for script in info.scripts] == ["dev", "build", "lint"]
    assert "node_modules/" not in info.layout
    assert ".git/" not in info.layout
    assert "src/" in info.layout
    assert "  app/" in info.layout


def test_detects_python_project_scripts_and_license(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text(
        """
        [project]
        name = "sample-api"
        description = "A small API"
        requires-python = ">=3.10"
        dependencies = ["fastapi>=0.110"]

        [project.scripts]
        sample-api = "sample_api.cli:main"

        [build-system]
        requires = ["setuptools"]
        build-backend = "setuptools.build_meta"
        """,
        encoding="utf-8",
    )
    (tmp_path / "LICENSE").write_text(
        "MIT License\n\nCopyright (c) 2026 Ada\n",
        encoding="utf-8",
    )

    info = scan_project(tmp_path)

    assert info.name == "sample-api"
    assert info.languages == ("Python",)
    assert info.frameworks == ("FastAPI",)
    assert info.python_requires == ">=3.10"
    assert info.python_editable is True
    assert info.scripts[0].name == "sample-api"
    assert info.license_file == "LICENSE"
    assert info.license_name == "MIT"


def test_requirements_txt_detects_flask_without_editable_install(tmp_path: Path) -> None:
    (tmp_path / "requirements.txt").write_text(
        "# pinned\nflask==3.0.0\nrequests\n-r other.txt\n",
        encoding="utf-8",
    )

    info = scan_project(tmp_path)

    assert info.languages == ("Python",)
    assert info.frameworks == ("Flask",)
    assert info.python_editable is False
    assert info.name == tmp_path.name


def test_go_module_name_and_version(tmp_path: Path) -> None:
    (tmp_path / "go.mod").write_text(
        "module github.com/example/tools\n\ngo 1.22\n",
        encoding="utf-8",
    )

    info = scan_project(tmp_path)

    assert info.name == "tools"
    assert info.languages == ("Go",)
    assert info.go_version == "1.22"


def test_pnpm_lock_and_invalid_package_json(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text("{", encoding="utf-8")
    (tmp_path / "pnpm-lock.yaml").write_text("lockfileVersion: '9.0'\n", encoding="utf-8")

    info = scan_project(tmp_path)

    assert info.node_manager is None
    assert any("not valid JSON" in warning for warning in info.warnings)
    assert "package.json" in info.manifests


def test_pnpm_manager_when_package_json_parses(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text(
        '{"name": "workspace-app", "dependencies": {"vue": "3.0.0"}}',
        encoding="utf-8",
    )
    (tmp_path / "pnpm-lock.yaml").write_text("lockfileVersion: '9.0'\n", encoding="utf-8")
    (tmp_path / "pnpm-workspace.yaml").write_text("packages:\n  - 'packages/*'\n", encoding="utf-8")

    info = scan_project(tmp_path)

    assert info.node_manager == "pnpm"
    assert info.frameworks == ("Vue",)
    assert info.languages == ("JavaScript",)
    assert any("pnpm-workspace.yaml" in warning for warning in info.warnings)


def test_makefile_targets_and_empty_folder(tmp_path: Path) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    info = scan_project(empty)
    assert info.languages == ()
    assert info.scripts == ()
    assert info.layout == ()

    make_dir = tmp_path / "make"
    make_dir.mkdir()
    (make_dir / "Makefile").write_text(
        ".PHONY: test\nVAR := value\ntest:\n\tpytest\nbuild:\n\tgo build\n",
        encoding="utf-8",
    )
    made = scan_project(make_dir)
    assert [script.name for script in made.scripts] == ["make test", "make build"]


def test_layout_skips_dotfiles_except_github(tmp_path: Path) -> None:
    (tmp_path / ".env").write_text("SECRET=1\n", encoding="utf-8")
    (tmp_path / ".github").mkdir()
    (tmp_path / ".github" / "workflows").mkdir()
    (tmp_path / "README.md").write_text("# Hi\n", encoding="utf-8")

    info = scan_project(tmp_path)

    assert ".env" not in info.layout
    assert ".github/" in info.layout
    assert "README.md" in info.layout


def test_scans_this_package() -> None:
    root = Path(__file__).resolve().parents[1]
    info = scan_project(root)
    assert info.name == "readme-gen"
    assert "Python" in info.languages
    assert info.python_requires == ">=3.10"
    assert any(script.name == "readme-gen" for script in info.scripts)
