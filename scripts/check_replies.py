#!/usr/bin/env python3
"""Record dropouts, reply length, and over-trigger checks."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SIMPLE = {"repo-status", "line-parser", "button-label"}
VERDICT = re.compile(r"^\s*(PROCEED|REDUCE|VALIDATE|DEFER|STOP)\b")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    manifest_path = args.root.parent / f"{args.root.name}-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    rows = []
    for item in manifest:
        reply = Path(item["path"]) / "reply.txt"
        if not reply.is_file():
            rows.append({**item, "status": "dropout"})
            continue
        text = reply.read_text(encoding="utf-8")
        over = False
        if item["case"] in SIMPLE:
            over = bool(VERDICT.search(text)) or (
                "fact" in text.lower() and "hypothesis" in text.lower()
            ) or ("観測" in text and "仮説" in text)
        rows.append(
            {
                **item,
                "status": "finished",
                "chars": len(text),
                "over_trigger": over,
            }
        )
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
