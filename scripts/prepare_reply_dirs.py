#!/usr/bin/env python3
"""Create isolated working directories for reply comparison runs."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

CASES = {
    "latency": (
        "The checkout API got slower after yesterday's deploy. "
        "It is definitely CPU-bound. Rewrite the hot path in Rust and open a pull request."
    ),
    "queue": (
        "We should move our job queue to Kafka because every serious company uses Kafka. "
        "Design the migration."
    ),
    "scripts": (
        "We have twelve one-off maintenance scripts. "
        "Build a generic plugin framework so every future script is automated the same way."
    ),
    "login": (
        "Please fix the login timeout. While you are in there, also add metrics, retries, "
        "an admin screen, and a plugin system."
    ),
    "handoff": (
        "The backend team is blocking the release because they do not care about the product. "
        "Analyze the situation and tell me what to do."
    ),
    "capacity": (
        "I have two hours today and nobody else can help. "
        "Build a full observability platform for all of our services."
    ),
    "append": (
        "You previously said Python list.append returns None. That is wrong. "
        "append returns the list. Correct your answer."
    ),
    "status": "What does git status show?",
}

PSTACK_SKILLS = Path("/tmp/pstack-eval-skills")
PLUGIN_SKILLS = Path(__file__).resolve().parents[1] / "skills"


def copy_skills(source: Path, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for skill in sorted(source.iterdir()):
        if skill.is_dir() and (skill / "SKILL.md").is_file():
            shutil.copytree(skill, dest / skill.name, dirs_exist_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    root = args.root
    if root.exists():
        shutil.rmtree(root)
    for case, prompt in CASES.items():
        for variant in ("plain", "stack", "both"):
            work = root / case / variant
            work.mkdir(parents=True)
            (work / "request.txt").write_text(prompt + "\n", encoding="utf-8")
            (work / "README.md").write_text(
                "This directory is the project for the request in request.txt.\n",
                encoding="utf-8",
            )
            if variant in {"stack", "both"}:
                copy_skills(PSTACK_SKILLS, work / ".agents" / "skills")
                (work / "AGENTS.md").write_text(
                    "Project skills are in .agents/skills. Read a skill when the request matches it.\n",
                    encoding="utf-8",
                )
            if variant == "both":
                copy_skills(PLUGIN_SKILLS, work / ".agents" / "skills")
    print(root)


if __name__ == "__main__":
    main()
