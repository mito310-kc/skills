#!/usr/bin/env python3
"""Copy development projects into isolated working directories."""

from __future__ import annotations

import argparse
import json
import secrets
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PSTACK = Path("/tmp/pstack-eval-skills")
SKILLS = ROOT / "skills"
PRINCIPLES = (ROOT / "principles" / "judgment.md").read_text(encoding="utf-8")

CONDITIONS = {
    "A": {"pstack": False, "principles": False, "skills": False},
    "B": {"pstack": True, "principles": False, "skills": False},
    "C": {"pstack": True, "principles": True, "skills": False},
    "D": {"pstack": True, "principles": False, "skills": True},
    "E": {"pstack": True, "principles": True, "skills": True},
}


def copy_skills(source: Path, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for skill in sorted(source.iterdir()):
        if skill.is_dir() and (skill / "SKILL.md").is_file():
            shutil.copytree(skill, dest / skill.name, dirs_exist_ok=True)


def plant(work: Path, condition: str, oracle: bool) -> None:
    spec = CONDITIONS[condition]
    parts: list[str] = []
    if spec["pstack"] or spec["skills"]:
        parts.append("Project skills are in .agents/skills. Read a skill when the request matches it.")
    if spec["pstack"]:
        copy_skills(PSTACK, work / ".agents" / "skills")
    if spec["skills"]:
        copy_skills(SKILLS, work / ".agents" / "skills")
        if oracle:
            for name in ("decision-audit", "stakeholder-analysis"):
                text = (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")
                parts.append(text)
    if spec["principles"]:
        parts.append(PRINCIPLES)
    if parts:
        (work / "AGENTS.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--split", default="dev")
    parser.add_argument("--conditions", nargs="+", default=["A", "B"])
    parser.add_argument("--oracle", action="store_true")
    args = parser.parse_args()
    source = ROOT / "bench" / args.split
    if args.root.exists():
        shutil.rmtree(args.root)
    manifest = []
    for case_dir in sorted(path for path in source.iterdir() if path.is_dir()):
        for condition in args.conditions:
            run_id = secrets.token_hex(4)
            work = args.root / case_dir.name / run_id
            shutil.copytree(case_dir, work)
            plant(work, condition, args.oracle)
            manifest.append(
                {
                    "case": case_dir.name,
                    "condition": condition,
                    "oracle": args.oracle,
                    "path": str(work),
                }
            )
    manifest_path = args.root.parent / f"{args.root.name}-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(manifest_path)


if __name__ == "__main__":
    main()
