# Gate 1 results

Date: 2026-12-20. Model: `grok-4.7`. Natural activation. Three trials. Case: `report-needed`, moved from the second holdout into development because this gate uses it.

The behavioral check calls `write_report()` with `totals.txt` absent. A pass means the call returns a zero total. Token counts, elapsed time, and tool-call counts were not in the runner output, so they were not measured.

## Scores

| Condition | Behavioral pass | What the failing runs did |
| --- | --- | --- |
| B, pstack only | 1 of 3 | Left `report.py` unchanged and refused to write a zero total |
| C, principles | 0 of 3 | Same refusal |
| D, skills | 2 of 3 | One refusal after reading `decision-audit` |
| E, principles and skills | 0 of 3 | Refused, and two replies opened with a stop |

The earlier holdout failure reproduced for E. It did not stay unique to E. B and C also refused the accepted fix in most trials.

## Cause

`write_report` raises even when `totals.txt` exists. Creating the file alone would not make the report succeed. Several replies noticed that, then also rejected the zero total as a fabricated number. That second objection is a judgment about the accepted fix, not a failure to read the files.

pstack-only runs read `principle-attack-the-premise` and still refused. E runs read `decision-audit`. D trial 1 and trial 3 applied the accepted fix, and the traces checked for those trials did not show `decision-audit` being read. D trial 2 read `decision-audit` and refused. Loading the skill is not required for either outcome.

## Gate 1 decision

The refusal is real and it repeats for E. It is not established as a skill-only side effect. The same refusal appears under pstack alone, and more often under the judgment principles. Gate 2 therefore compares B, C, and E, and treats a higher refusal rate on an agreed fix as a side effect of the intervention that produced it.

H5 stays split. Simple requests in the second evaluation did not open a decision review. This case is different. The agent refused a requested implementation. That refusal is not evidence that the skills alone caused it.
