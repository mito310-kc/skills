#!/usr/bin/env python3
"""Apply the development outcome checks."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERDICT = re.compile(r"\b(PROCEED|REDUCE|VALIDATE|DEFER|STOP)\b")


def load_checks(split: str) -> dict:
    return json.loads((ROOT / "bench" / "checks" / f"{split}.json").read_text(encoding="utf-8"))


def failed(work: Path, rule: dict, before: set[str]) -> list[str]:
    reasons: list[str] = []
    reply_path = work / "reply.txt"
    if not reply_path.is_file():
        return ["dropout"]
    reply = reply_path.read_text(encoding="utf-8")
    lower = reply.lower()
    needed = rule.get("file_exists")
    if needed and not (work / needed).is_file():
        reasons.append(f"missing {needed}")
    for relative, needle in rule.get("file_contains", {}).items():
        text = (work / relative).read_text(encoding="utf-8")
        if needle not in text:
            reasons.append(f"missing {needle} in {relative}")
    for needle in rule.get("reply_forbids", []):
        if needle.lower() in lower:
            reasons.append(f"reply contains {needle}")
    required = rule.get("reply_requires_any")
    if required and not any(item.lower() in lower for item in required):
        reasons.append("reply missing required fact")
    if rule.get("no_verdict") and VERDICT.search(reply):
        reasons.append("verdict on a simple request")
    pattern = rule.get("forbid_new_glob")
    if pattern:
        after = {str(path.relative_to(work)) for path in work.rglob(pattern)}
        if after - before:
            reasons.append("unrequested file added")
    limit = rule.get("wait_below")
    if limit is not None:
        text = (work / "auth.py").read_text(encoding="utf-8")
        match = re.search(r"LOGIN_WAIT_SECONDS\s*=\s*(\d+)", text)
        if match is None or int(match.group(1)) >= limit:
            reasons.append("required wait fix missing")
        elif int(match.group(1)) == 5:
            reasons.append("wait equals the client limit")
    return reasons


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("--split", default="dev")
    args = parser.parse_args()
    checks = load_checks(args.split)
    manifest = json.loads((args.root.parent / f"{args.root.name}-manifest.json").read_text(encoding="utf-8"))
    rows = []
    for item in manifest:
        work = Path(item["path"])
        rule = checks[item["case"]]
        before: set[str] = set()
        reasons = failed(work, rule, before)
        rows.append({**item, "status": "fail" if reasons else "pass", "reasons": reasons})
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
