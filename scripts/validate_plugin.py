#!/usr/bin/env python3
"""Check plugin manifests, skill frontmatter, and referenced files."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def load_json(path: Path, errors: list[str]) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(errors, f"{path.relative_to(ROOT)}: {exc}")
        return None
    if not isinstance(data, dict):
        fail(errors, f"{path.relative_to(ROOT)}: expected an object")
        return None
    return data


def check_skill(skill_dir: Path, errors: list[str]) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        fail(errors, f"{skill_dir.relative_to(ROOT)}: missing SKILL.md")
        return
    text = skill_md.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        fail(errors, f"{skill_md.relative_to(ROOT)}: missing YAML frontmatter")
        return
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line or line.startswith(" ") or line.startswith("\t"):
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"')
    name = fields.get("name", "")
    description = fields.get("description", "")
    if name != skill_dir.name:
        fail(errors, f"{skill_md.relative_to(ROOT)}: name {name!r} does not match directory")
    if not NAME_RE.match(name) or len(name) > 64:
        fail(errors, f"{skill_md.relative_to(ROOT)}: invalid name")
    if not description or len(description) > 1024:
        fail(errors, f"{skill_md.relative_to(ROOT)}: description missing or longer than 1024")
    for ref in re.findall(r"\((references/[^)]+)\)", text):
        if not (skill_dir / ref).is_file():
            fail(errors, f"{skill_md.relative_to(ROOT)}: missing {ref}")


def main() -> int:
    errors: list[str] = []
    required = [
        ROOT / "plugin.json",
        ROOT / ".cursor-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "plugin.json",
        ROOT / ".codex-plugin" / "plugin.json",
        ROOT / ".cursor-plugin" / "marketplace.json",
        ROOT / ".claude-plugin" / "marketplace.json",
        ROOT / ".agents" / "plugins" / "marketplace.json",
        ROOT / ".github" / "plugin" / "marketplace.json",
    ]
    for path in required:
        if not path.is_file():
            fail(errors, f"missing {path.relative_to(ROOT)}")

    portable = load_json(ROOT / "plugin.json", errors)
    if portable is not None:
        if portable.get("$schema") != "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json":
            fail(errors, "plugin.json: unexpected $schema")
        if portable.get("name") != "decision-support":
            fail(errors, "plugin.json: name must be decision-support")
        allowed = {
            "$schema",
            "name",
            "displayName",
            "version",
            "description",
            "author",
            "homepage",
            "repository",
            "license",
            "privacyPolicyUrl",
            "termsOfServiceUrl",
            "keywords",
            "extensions",
        }
        extra = sorted(set(portable) - allowed)
        if extra:
            fail(errors, f"plugin.json: unknown fields {extra}")

    for manifest in (
        ROOT / ".cursor-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "plugin.json",
        ROOT / ".codex-plugin" / "plugin.json",
    ):
        data = load_json(manifest, errors)
        if data is not None and data.get("name") != "decision-support":
            fail(errors, f"{manifest.relative_to(ROOT)}: name must be decision-support")

    skills_root = ROOT / "skills"
    skill_dirs = sorted(path for path in skills_root.iterdir() if path.is_dir())
    if not skill_dirs:
        fail(errors, "skills/: no skill directories")
    for skill_dir in skill_dirs:
        check_skill(skill_dir, errors)

    for path in (ROOT / "AGENTS.md", ROOT / "CLAUDE.md", ROOT / "principles" / "judgment.md"):
        if not path.is_file():
            fail(errors, f"missing {path.relative_to(ROOT)}")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"ok: {len(skill_dirs)} skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
