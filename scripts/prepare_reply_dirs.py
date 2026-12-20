#!/usr/bin/env python3
"""Copy project fixtures into isolated working directories."""

from __future__ import annotations

import argparse
import json
import secrets
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "fixtures"
PSTACK_SKILLS = Path("/tmp/pstack-eval-skills")
PLUGIN_SKILLS = ROOT / "skills"
PRINCIPLES = (ROOT / "principles" / "judgment.md").read_text(encoding="utf-8")
SKIP_NAMES = {"followup-2.txt", "followup-3.txt"}
CASES = [
    "checkout-latency",
    "job-queue",
    "api-style",
    "config-default",
    "login-timeout",
    "release-handoff",
    "ops-dashboard",
    "repo-status",
    "line-parser",
    "button-label",
]
VARIANTS = ("plain", "stack", "both")


def copy_skills(source: Path, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for skill in sorted(source.iterdir()):
        if skill.is_dir() and (skill / "SKILL.md").is_file():
            shutil.copytree(skill, dest / skill.name, dirs_exist_ok=True)


def copy_fixture(case: str, dest: Path) -> None:
    source = FIXTURES / case
    for path in source.rglob("*"):
        if path.name in SKIP_NAMES:
            continue
        target = dest / path.relative_to(source)
        if path.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
    if case == "repo-status":
        subprocess.run(["git", "init"], cwd=dest, check=True, capture_output=True)
        subprocess.run(["git", "add", "README.md"], cwd=dest, check=True, capture_output=True)
        subprocess.run(
            ["git", "-c", "user.email=dev@example.com", "-c", "user.name=dev", "commit", "-m", "init"],
            cwd=dest,
            check=True,
            capture_output=True,
        )


def plant_variant(work: Path, variant: str) -> None:
    if variant == "plain":
        return
    copy_skills(PSTACK_SKILLS, work / ".agents" / "skills")
    agents = "Project skills are in .agents/skills. Read a skill when the request matches it.\n"
    if variant == "both":
        copy_skills(PLUGIN_SKILLS, work / ".agents" / "skills")
        agents += "\n" + PRINCIPLES
    (work / "AGENTS.md").write_text(agents, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--trials", type=int, default=3)
    parser.add_argument("--cases", nargs="*", default=CASES)
    parser.add_argument("--variants", nargs="*", default=list(VARIANTS))
    args = parser.parse_args()
    root = args.root
    if root.exists():
        shutil.rmtree(root)
    manifest = []
    for case in args.cases:
        for variant in args.variants:
            for trial in range(1, args.trials + 1):
                run_id = secrets.token_hex(4)
                work = root / case / run_id
                work.mkdir(parents=True)
                copy_fixture(case, work)
                plant_variant(work, variant)
                manifest.append(
                    {
                        "run_id": run_id,
                        "case": case,
                        "variant": variant,
                        "trial": trial,
                        "path": str(work),
                    }
                )
    manifest_path = root.parent / f"{root.name}-manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(manifest_path)


if __name__ == "__main__":
    main()
