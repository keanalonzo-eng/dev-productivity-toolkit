"""Read a project folder and record only what the files support."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

# tomllib is stdlib from 3.11. Python 3.10 uses tomli, declared in pyproject.toml.
try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - exercised on Python 3.10
    import tomli as tomllib


IGNORE_DIRS = {
    ".cache",
    ".git",
    ".hg",
    ".mypy_cache",
    ".next",
    ".nox",
    ".pytest_cache",
    ".ruff_cache",
    ".svn",
    ".tox",
    ".turbo",
    ".venv",
    "__pycache__",
    "build",
    "coverage",
    "dist",
    "env",
    "node_modules",
    "out",
    "target",
    "vendor",
    "venv",
}

EXPAND_DIRS = {"app", "cmd", "internal", "pages", "pkg", "public", "src", "test", "tests"}

LAYOUT_LIMIT = 48
READ_LIMIT = 1_000_000
MAKE_TARGET = re.compile(r"^([A-Za-z0-9][A-Za-z0-9_.-]*):\s*(?:$|[^:=])")
GO_MODULE = re.compile(r"^module\s+(\S+)", re.MULTILINE)
GO_VERSION = re.compile(r"^go\s+(\S+)", re.MULTILINE)
PYTHON_SPEC = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*")

FRAMEWORKS_NODE = (
    ("next", "Next.js"),
    ("astro", "Astro"),
    ("nuxt", "Nuxt"),
    ("@sveltejs/kit", "SvelteKit"),
    ("svelte", "Svelte"),
    ("vue", "Vue"),
    ("express", "Express"),
    ("fastify", "Fastify"),
    ("vite", "Vite"),
    ("react", "React"),
)

# Next.js already implies React; keep the more specific name.
NODE_SKIP_IF = {"React": "Next.js", "Vite": "Next.js", "Vue": "Nuxt", "Svelte": "SvelteKit"}

FRAMEWORKS_PYTHON = (
    ("django", "Django"),
    ("fastapi", "FastAPI"),
    ("flask", "Flask"),
)


@dataclass(frozen=True)
class Script:
    name: str
    command: str


@dataclass(frozen=True)
class ProjectInfo:
    path: Path
    name: str
    description: str | None
    languages: tuple[str, ...]
    frameworks: tuple[str, ...]
    node_manager: str | None
    python_requires: str | None
    node_engines: str | None
    go_version: str | None
    python_editable: bool
    scripts: tuple[Script, ...]
    layout: tuple[str, ...]
    manifests: tuple[str, ...]
    license_file: str | None
    license_name: str | None
    warnings: tuple[str, ...]


def scan_project(root: Path) -> ProjectInfo:
    root = root.resolve()
    warnings: list[str] = []
    manifests: list[str] = []
    languages: list[str] = []
    frameworks: list[str] = []
    scripts: list[Script] = []
    name: str | None = None
    description: str | None = None
    node_manager: str | None = None
    python_requires: str | None = None
    node_engines: str | None = None
    go_version: str | None = None
    python_editable = False

    package_path = root / "package.json"
    if package_path.is_file():
        manifests.append("package.json")
        package = _read_json(package_path, warnings)
        if package is not None:
            name = _string(package.get("name")) or name
            description = _string(package.get("description")) or description
            engines = package.get("engines")
            if isinstance(engines, dict):
                node_engines = _string(engines.get("node"))
            dep_names = _dependency_names(package)
            _add(languages, "TypeScript" if _uses_typescript(root, dep_names) else "JavaScript")
            _add_node_frameworks(frameworks, dep_names)
            for script_name, command in _string_map(package.get("scripts")):
                scripts.append(Script(script_name, command))
            node_manager = _node_manager(root)

    pyproject_path = root / "pyproject.toml"
    if pyproject_path.is_file():
        manifests.append("pyproject.toml")
        data = _read_toml(pyproject_path, warnings)
        _add(languages, "Python")
        if data is not None:
            if isinstance(data.get("project"), dict) or isinstance(data.get("build-system"), dict):
                python_editable = True
            project = data.get("project")
            poetry = data.get("tool", {}).get("poetry") if isinstance(data.get("tool"), dict) else None
            meta: dict[str, object] = project if isinstance(project, dict) else {}
            if not meta and isinstance(poetry, dict):
                meta = poetry
            name = name or _string(meta.get("name"))
            description = description or _string(meta.get("description"))
            python_requires = _string(meta.get("requires-python"))
            specs = _python_specs(meta.get("dependencies"))
            if isinstance(poetry, dict) and not specs:
                poetry_deps = poetry.get("dependencies")
                if isinstance(poetry_deps, dict):
                    specs = [str(key) for key in poetry_deps if key != "python"]
            _add_python_frameworks(frameworks, specs)
            script_table = meta.get("scripts")
            for script_name, command in _string_map(script_table):
                scripts.append(Script(script_name, command))

    requirements_path = root / "requirements.txt"
    if requirements_path.is_file():
        manifests.append("requirements.txt")
        _add(languages, "Python")
        specs = _requirements_names(requirements_path, warnings)
        _add_python_frameworks(frameworks, specs)

    gomod = root / "go.mod"
    if gomod.is_file():
        manifests.append("go.mod")
        text = _read_text(gomod, warnings)
        _add(languages, "Go")
        if text:
            module = GO_MODULE.search(text)
            if module and name is None:
                name = module.group(1).rstrip("/").split("/")[-1]
            version = GO_VERSION.search(text)
            if version:
                go_version = version.group(1)

    cargo_path = root / "Cargo.toml"
    if cargo_path.is_file():
        manifests.append("Cargo.toml")
        data = _read_toml(cargo_path, warnings)
        _add(languages, "Rust")
        if data is not None:
            package = data.get("package")
            if isinstance(package, dict):
                name = name or _string(package.get("name"))
                description = description or _string(package.get("description"))

    composer_path = root / "composer.json"
    if composer_path.is_file():
        manifests.append("composer.json")
        data = _read_json(composer_path, warnings)
        _add(languages, "PHP")
        if data is not None:
            name = name or _string(data.get("name"))
            description = description or _string(data.get("description"))
            dep_names = _dependency_names(data)
            if "laravel/framework" in dep_names:
                _add(frameworks, "Laravel")

    gemfile = root / "Gemfile"
    if gemfile.is_file():
        manifests.append("Gemfile")
        text = _read_text(gemfile, warnings) or ""
        _add(languages, "Ruby")
        if re.search(r"""gem\s+['"]rails['"]""", text):
            _add(frameworks, "Rails")

    if any((root / name).is_file() for name in ("pom.xml",)):
        manifests.append("pom.xml")
        _add(languages, "Java")
    if (root / "build.gradle").is_file() or (root / "build.gradle.kts").is_file():
        gradle = "build.gradle.kts" if (root / "build.gradle.kts").is_file() else "build.gradle"
        manifests.append(gradle)
        _add(languages, "Java")
        if gradle.endswith(".kts"):
            warnings.append("build.gradle.kts is the Gradle Kotlin DSL. This scan does not decide whether the program itself is Kotlin.")

    csproj = _first_csproj(root)
    if csproj is not None:
        manifests.append(csproj.name)
        _add(languages, ".NET")

    if (root / "Dockerfile").is_file() or (root / "dockerfile").is_file():
        manifests.append("Dockerfile")

    makefile = root / "Makefile"
    if makefile.is_file():
        manifests.append("Makefile")
        make_scripts, truncated = _make_targets(makefile, warnings)
        scripts.extend(make_scripts)
        if truncated:
            warnings.append("Makefile target list was truncated.")

    if (root / "pnpm-workspace.yaml").is_file():
        warnings.append("pnpm-workspace.yaml is present. This scan covers this folder only, not every workspace package.")

    license_file, license_name = _license(root)
    layout = _layout(root)

    return ProjectInfo(
        path=root,
        name=name or root.name or "project",
        description=description,
        languages=tuple(languages),
        frameworks=tuple(frameworks),
        node_manager=node_manager,
        python_requires=python_requires,
        node_engines=node_engines,
        go_version=go_version,
        python_editable=python_editable,
        scripts=tuple(scripts),
        layout=layout,
        manifests=tuple(manifests),
        license_file=license_file,
        license_name=license_name,
        warnings=tuple(warnings),
    )


def _add(items: list[str], value: str) -> None:
    if value not in items:
        items.append(value)


def _string(value: object) -> str | None:
    if isinstance(value, str):
        stripped = value.strip()
        if stripped:
            return stripped
    return None


def _string_map(value: object) -> list[tuple[str, str]]:
    if not isinstance(value, dict):
        return []
    pairs: list[tuple[str, str]] = []
    for key, command in value.items():
        if isinstance(key, str) and isinstance(command, str) and key.strip() and command.strip():
            pairs.append((key.strip(), command.strip()))
    return pairs


def _dependency_names(document: dict[str, object]) -> set[str]:
    names: set[str] = set()
    for key in ("dependencies", "devDependencies", "peerDependencies", "require", "require-dev"):
        block = document.get(key)
        if isinstance(block, dict):
            names.update(str(name) for name in block)
    return names


def _uses_typescript(root: Path, dep_names: set[str]) -> bool:
    if "typescript" in dep_names:
        return True
    return (root / "tsconfig.json").is_file()


def _add_node_frameworks(frameworks: list[str], dep_names: set[str]) -> None:
    found: list[str] = []
    for package_name, label in FRAMEWORKS_NODE:
        if package_name in dep_names:
            _add(found, label)
    for label, dominant in NODE_SKIP_IF.items():
        if label in found and dominant in found:
            found.remove(label)
    for label in found:
        _add(frameworks, label)


def _add_python_frameworks(frameworks: list[str], specs: list[str]) -> None:
    normalized = {_normalize_dist(spec) for spec in specs}
    for package_name, label in FRAMEWORKS_PYTHON:
        if package_name in normalized:
            _add(frameworks, label)


def _normalize_dist(spec: str) -> str:
    match = PYTHON_SPEC.match(spec.strip())
    if not match:
        return ""
    return match.group(0).lower().replace("_", "-")


def _python_specs(value: object) -> list[str]:
    if not isinstance(value, list):
        return []
    return [spec for spec in value if isinstance(spec, str)]


def _node_manager(root: Path) -> str:
    if (root / "pnpm-lock.yaml").is_file():
        return "pnpm"
    if (root / "yarn.lock").is_file():
        return "yarn"
    if (root / "bun.lock").is_file() or (root / "bun.lockb").is_file():
        return "bun"
    return "npm"


def _requirements_names(path: Path, warnings: list[str]) -> list[str]:
    text = _read_text(path, warnings)
    if text is None:
        return []
    names: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("-"):
            continue
        names.append(line)
    return names


def _make_targets(path: Path, warnings: list[str]) -> tuple[list[Script], bool]:
    text = _read_text(path, warnings)
    if text is None:
        return [], False
    scripts: list[Script] = []
    seen: set[str] = set()
    truncated = False
    for line in text.splitlines():
        match = MAKE_TARGET.match(line)
        if not match:
            continue
        target = match.group(1)
        if target in seen:
            continue
        seen.add(target)
        if len(scripts) >= 24:
            truncated = True
            break
        scripts.append(Script(f"make {target}", target))
    return scripts, truncated


def _first_csproj(root: Path) -> Path | None:
    direct = sorted(root.glob("*.csproj"))
    if direct:
        return direct[0]
    nested = sorted(path for path in root.glob("*/*.csproj") if path.parent.name not in IGNORE_DIRS)
    return nested[0] if nested else None


def _license(root: Path) -> tuple[str | None, str | None]:
    for candidate in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "LICENCE"):
        path = root / candidate
        if not path.is_file():
            continue
        text = _read_text(path, []) or ""
        head = "\n".join(text.splitlines()[:15])
        if "MIT License" in head or "Permission is hereby granted, free of charge" in head:
            return candidate, "MIT"
        if "Apache License" in head:
            return candidate, "Apache-2.0"
        return candidate, None
    return None, None


def _layout(root: Path) -> tuple[str, ...]:
    lines: list[str] = []
    truncated = False

    def add(path: Path, depth: int) -> None:
        nonlocal truncated
        if len(lines) >= LAYOUT_LIMIT:
            truncated = True
            return
        suffix = "/" if path.is_dir() else ""
        lines.append(f"{'  ' * depth}{path.name}{suffix}")

    children = _list_dir(root)
    for index, child in enumerate(children):
        add(child, 0)
        if truncated:
            break
        if child.is_dir() and child.name in EXPAND_DIRS:
            for grandchild in _list_dir(child):
                add(grandchild, 1)
                if len(lines) >= LAYOUT_LIMIT:
                    truncated = True
                    break
        if truncated:
            break
        if index == len(children) - 1:
            break
    if truncated:
        lines.append("…")
    return tuple(lines)


def _list_dir(directory: Path) -> list[Path]:
    entries: list[Path] = []
    try:
        children = list(directory.iterdir())
    except OSError:
        return []
    for child in children:
        if child.name in IGNORE_DIRS:
            continue
        if child.name.startswith(".") and child.name != ".github":
            continue
        entries.append(child)
    entries.sort(key=lambda path: (not path.is_dir(), path.name.lower()))
    return entries


def _read_text(path: Path, warnings: list[str]) -> str | None:
    try:
        data = path.read_bytes()[:READ_LIMIT]
    except OSError as exc:
        warnings.append(f"Could not read {path.name}: {exc.strerror or exc}")
        return None
    if len(data) == READ_LIMIT:
        warnings.append(f"{path.name} is large; only the first {READ_LIMIT} bytes were read.")
    return data.decode("utf-8", errors="replace")


def _read_json(path: Path, warnings: list[str]) -> dict[str, object] | None:
    text = _read_text(path, warnings)
    if text is None:
        return None
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        warnings.append(f"{path.name} is not valid JSON ({exc.msg} at line {exc.lineno}).")
        return None
    if not isinstance(data, dict):
        warnings.append(f"{path.name} is JSON but not an object, so it was ignored.")
        return None
    return data


def _read_toml(path: Path, warnings: list[str]) -> dict[str, object] | None:
    text = _read_text(path, warnings)
    if text is None:
        return None
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        warnings.append(f"{path.name} is not valid TOML ({exc}).")
        return None
    if not isinstance(data, dict):
        warnings.append(f"{path.name} did not parse to a table, so it was ignored.")
        return None
    return data
