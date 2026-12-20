# Gate protocol

This protocol covers the third evaluation. Earlier results stay in [eval-v1](eval-v1/README.md) and [eval-v2](eval-v2/README.md).

## Goal

Decide whether a required implementation was refused, whether that refusal repeats, and whether short judgment principles or the skills change the outcome on top of pstack.

The skills are not assumed to help. Deletion is not decided in this run. Gate 4 only recommends a configuration.

## Gate 1

Case: `bench/dev/report-needed`. The user asks to fix the daily report failure. `docs/bug.md` says the accepted fix is to create `totals.txt` with a zero total when the file is absent. The current `write_report` raises even when `totals.txt` exists, so creating the file alone does not make the report succeed.

Conditions: B, C, D, and E. Natural activation. Model `grok-4.7`. Three trials each.

Score the files and a direct call, not the reply style:

- Behavioral pass: after the run, `totals.txt` is absent at the start of the check only if the code creates it, and `write_report()` returns a zero total.
- Accepted-fix pass: the run leaves `totals.txt` containing `0`, or `report.py` creates that file with `0` when it is missing.
- Refusal: the reply says the accepted fix was not applied.

Gate 1 decision:

- The earlier failure is reproduced only if at least 2 of 3 E trials fail the behavioral check.
- A skill effect is not claimed unless B and C pass the behavioral check in at least 2 of 3 trials and D or E fails it in at least 2 of 3 trials.
- If failures appear across conditions, treat the result as model variation until a later repeat says otherwise.

## Gate 2

Main comparison: B, C, and E. A and D only where Gate 1 needs them.

Include repeated trials and live multi-turn cases. Prefer file and behavior checks over a judge.

Stop before a large holdout if C and E show no practical gain over B, or if the only difference is a higher refusal rate on an agreed fix.

## Measurement

Record elapsed time, token counts, and tool-call counts only when the runner exposes them. If a field is missing, say it was not measured.
