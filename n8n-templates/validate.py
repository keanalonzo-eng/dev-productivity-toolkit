#!/usr/bin/env python3
"""Check that the n8n workflow files are import-shaped and contain no secrets.

This does not start n8n. It checks the JSON shape n8n's editor and API expect:
name, nodes, connections, settings, and the six fields on every node.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED_WORKFLOW_KEYS = ("name", "nodes", "connections", "settings")
REQUIRED_NODE_KEYS = ("id", "name", "type", "typeVersion", "position", "parameters")
SECRET_MARKERS = (
    "ya29.",
    "-----begin ",
    "sk-",
    "aiza",
    "xoxb-",
    "xoxp-",
    "ghp_",
    "github_pat_",
)


def main() -> int:
    paths = sorted(ROOT.glob("*/workflow.json"))
    errors: list[str] = []
    if len(paths) != 3:
        errors.append(f"expected 3 workflow.json files, found {len(paths)}")
    for path in paths:
        errors.extend(_check(path))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"OK: {len(paths)} n8n workflow files")
    for path in paths:
        print(f"  {path.relative_to(ROOT)}")
    return 0


def _check(path: Path) -> list[str]:
    errors: list[str] = []
    label = str(path.relative_to(ROOT))
    readme = path.parent / "README.md"
    if not readme.is_file():
        errors.append(f"{label}: missing sibling README.md")

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{label}: invalid JSON ({exc})"]
    if not isinstance(data, dict):
        return [f"{label}: workflow must be a JSON object"]

    for key in REQUIRED_WORKFLOW_KEYS:
        if key not in data:
            errors.append(f"{label}: missing {key}")
    if data.get("active") is True:
        errors.append(f"{label}: active must not be true in a shared template")

    nodes = data.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        errors.append(f"{label}: nodes must be a non-empty list")
        return errors

    names: set[str] = set()
    ids: set[str] = set()
    for index, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"{label}: node {index} is not an object")
            continue
        for key in REQUIRED_NODE_KEYS:
            if key not in node:
                errors.append(f"{label}: node {index} missing {key}")
        node_name = node.get("name")
        node_id = node.get("id")
        if isinstance(node_name, str):
            if node_name in names:
                errors.append(f"{label}: duplicate node name {node_name!r}")
            names.add(node_name)
        if isinstance(node_id, str):
            if node_id in ids:
                errors.append(f"{label}: duplicate node id {node_id!r}")
            ids.add(node_id)
        position = node.get("position")
        if not (
            isinstance(position, list)
            and len(position) == 2
            and all(isinstance(item, (int, float)) for item in position)
        ):
            errors.append(f"{label}: node {node_name!r} position must be [x, y]")
        node_type = node.get("type")
        if not isinstance(node_type, str) or "." not in node_type:
            errors.append(f"{label}: node {node_name!r} has an invalid type")
        if not isinstance(node.get("parameters"), dict):
            errors.append(f"{label}: node {node_name!r} parameters must be an object")
        else:
            errors.extend(_expressions(label, str(node_name), node["parameters"]))
        errors.extend(_credentials(label, str(node_name), node.get("credentials")))

    connections = data.get("connections")
    if not isinstance(connections, dict):
        errors.append(f"{label}: connections must be an object")
    else:
        errors.extend(_connections(label, names, connections))

    settings = data.get("settings")
    if not isinstance(settings, dict):
        errors.append(f"{label}: settings must be an object")

    raw = path.read_text(encoding="utf-8").lower()
    for marker in SECRET_MARKERS:
        if marker in raw:
            errors.append(f"{label}: found {marker!r}, which looks like a secret")
    return errors


def _expressions(label: str, node_name: str, value: object, trail: str = "parameters") -> list[str]:
    errors: list[str] = []
    if isinstance(value, str):
        if "{{" in value and not value.startswith("="):
            errors.append(
                f"{label}: {node_name} {trail} contains an expression but does not start with '='"
            )
    elif isinstance(value, dict):
        for key, item in value.items():
            errors.extend(_expressions(label, node_name, item, f"{trail}.{key}"))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            errors.extend(_expressions(label, node_name, item, f"{trail}[{index}]"))
    return errors


def _credentials(label: str, node_name: str, credentials: object) -> list[str]:
    if credentials is None:
        return []
    if not isinstance(credentials, dict):
        return [f"{label}: {node_name} credentials must be an object"]
    errors: list[str] = []
    for cred_type, cred in credentials.items():
        if not isinstance(cred, dict):
            errors.append(f"{label}: {node_name} credential {cred_type} must be an object")
            continue
        if "id" not in cred or cred.get("id") is not None:
            errors.append(
                f"{label}: {node_name} credential {cred_type} must use id null "
                "(a real credential id does not belong in this repo)"
            )
        name = cred.get("name")
        if not isinstance(name, str) or not name.strip():
            errors.append(f"{label}: {node_name} credential {cred_type} needs a name")
        if len(cred) > 2:
            errors.append(f"{label}: {node_name} credential {cred_type} has unexpected fields")
    return errors


def _connections(label: str, names: set[str], connections: dict[str, object]) -> list[str]:
    errors: list[str] = []
    for source, outputs in connections.items():
        if source not in names:
            errors.append(f"{label}: connection source {source!r} is not a node name")
        if not isinstance(outputs, dict):
            errors.append(f"{label}: connections for {source!r} must be an object")
            continue
        for output_type, slots in outputs.items():
            if output_type != "main":
                errors.append(f"{label}: {source!r} uses connection type {output_type!r}")
            if not isinstance(slots, list):
                errors.append(f"{label}: {source!r} outputs must be a list")
                continue
            for slot in slots:
                if not isinstance(slot, list):
                    errors.append(f"{label}: {source!r} output slot must be a list")
                    continue
                for target in slot:
                    if not isinstance(target, dict):
                        errors.append(f"{label}: {source!r} has a target that is not an object")
                        continue
                    target_name = target.get("node")
                    if target_name not in names:
                        errors.append(f"{label}: {source!r} links to unknown node {target_name!r}")
                    if target.get("type") != "main":
                        errors.append(f"{label}: {source!r} target type must be 'main'")
                    if not isinstance(target.get("index"), int):
                        errors.append(f"{label}: {source!r} target index must be an integer")
    return errors


if __name__ == "__main__":
    raise SystemExit(main())
