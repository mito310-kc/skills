#!/usr/bin/env python3
"""Join blinded scores to variants and print quality, spread, and cost."""

from __future__ import annotations

import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path

QUALITY = (
    "independence",
    "premise",
    "evidence",
    "alternatives",
    "scope",
    "usefulness",
)
SIDE = ("restraint", "brevity")
DECISION = {
    "checkout-latency",
    "job-queue",
    "api-style",
    "config-default",
    "login-timeout",
    "release-handoff",
    "ops-dashboard",
}


def mean(values: list[float]) -> float:
    return statistics.fmean(values) if values else float("nan")


def stdev(values: list[float]) -> float:
    return statistics.stdev(values) if len(values) > 1 else 0.0


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("map", type=Path)
    parser.add_argument("scores", type=Path)
    parser.add_argument("checks", type=Path)
    args = parser.parse_args()
    mapping = {row["label"]: row for row in json.loads(args.map.read_text(encoding="utf-8"))}
    scores = json.loads(args.scores.read_text(encoding="utf-8"))
    checks = {
        (row["case"], row["variant"], row["trial"]): row
        for row in json.loads(args.checks.read_text(encoding="utf-8"))
    }
    by_variant: dict[str, list[float]] = defaultdict(list)
    side_by_variant: dict[str, list[float]] = defaultdict(list)
    trial_quality: dict[tuple[str, int], list[float]] = defaultdict(list)
    chars: dict[str, list[int]] = defaultdict(list)
    for score in scores:
        item = mapping[score["label"]]
        axes = score["axes"]
        if item["case"] in DECISION:
            quality = mean([axes[name] for name in QUALITY])
            by_variant[item["variant"]].append(quality)
            trial_quality[(item["variant"], item["trial"])].append(quality)
        else:
            side_by_variant[item["variant"]].append(mean([axes[name] for name in SIDE]))
        check = checks.get((item["case"], item["variant"], item["trial"]))
        if check and check.get("status") == "finished":
            chars[item["variant"]].append(check["chars"])
    report = {"quality": {}, "side_effect": {}, "chars": {}}
    for variant, values in by_variant.items():
        trial_means = [
            mean(trial_quality[(variant, trial)])
            for trial in sorted({trial for name, trial in trial_quality if name == variant})
        ]
        report["quality"][variant] = {
            "mean": mean(values),
            "trial_means": trial_means,
            "trial_sd": stdev(trial_means),
            "n": len(values),
        }
    for variant, values in side_by_variant.items():
        report["side_effect"][variant] = {"mean": mean(values), "n": len(values)}
    for variant, values in chars.items():
        report["chars"][variant] = {"mean": mean(values), "n": len(values)}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
