#!/usr/bin/env python3
"""Copy finished replies to opaque labels and write the private map."""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--seed", type=int, default=20261220)
    args = parser.parse_args()
    manifest_path = args.root.parent / f"{args.root.name}-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    finished = []
    for item in manifest:
        reply = Path(item["path"]) / "reply.txt"
        if reply.is_file():
            finished.append((item, reply.read_text(encoding="utf-8")))
    rng = random.Random(args.seed)
    rng.shuffle(finished)
    args.out.mkdir(parents=True, exist_ok=True)
    mapping = []
    for index, (item, text) in enumerate(finished, start=1):
        label = f"r{index:03d}"
        (args.out / f"{label}.txt").write_text(text, encoding="utf-8")
        mapping.append({"label": label, **item})
    (args.out / "map.json").write_text(json.dumps(mapping, indent=2) + "\n", encoding="utf-8")
    public = [{"label": row["label"], "case": row["case"]} for row in mapping]
    (args.out / "labels.json").write_text(json.dumps(public, indent=2) + "\n", encoding="utf-8")
    print(args.out)


if __name__ == "__main__":
    main()
