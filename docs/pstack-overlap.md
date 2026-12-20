# pstack overlap

Source: [cursor/plugins pstack](https://github.com/cursor/plugins/tree/main/pstack) at commit `6e5454d3122958dd6a90e7299668a37cf2440ec3`, plugin version `0.15.51`, read on 2026-12-20.

pstack is an engineering workflow plugin. Its skills and principles optimize how work is done after the work is chosen. They do not decide whether a consequential action should happen, and they do not analyze a people problem across parties.

## What pstack already covers

| pstack piece | What it does | Gap left |
| --- | --- | --- |
| poteto-mode | Routes engineering work through playbooks and principles. | Does not audit whether the requested work should proceed. |
| architect | Sketches types and module shape before code. | Starts after the decision to build. |
| arena | Runs parallel attempts and grafts the best parts. | Compares solutions, not whether to act. |
| interrogate | Tries to break a change or design, and keeps findings a run proves. | Reviews an artifact that already exists. |
| reframe | Teaches expert words and rewrites a description. | Does not judge necessity, cost, or capacity. |
| Laziness Protocol | Prefers the smallest change. | Applies after the task is accepted. |
| Subtract Before You Add | Removes dead weight before adding. | Does not compare keep, shrink, delay, and stop as decision options. |
| Attack the Premise | Tests a shared premise after two fixes fail the same gate. | Fires late, after failed fixes. |
| Build the Lever | Builds a tool that does or proves the work. | Assumes the work should be done. |
| Autonomy, including "No is an acceptable answer" | Allows a candid refusal. | Gives no procedure for evidence, alternatives, cost, or capacity. |
| Never Block on the Human | Proceeds on reversible work. | Can push an agent to execute before the goal is checked. |
| Prove It Works | Verifies the real artifact. | Checks execution, not adoption. |

pstack's eval playbook is the evaluation method used for this plugin. This plugin does not add a second eval orchestrator.

## What this plugin adds

- `decision-audit` runs before solution design when necessity is unsettled. It returns `PROCEED`, `REDUCE`, `VALIDATE`, `DEFER`, or `STOP`.
- `stakeholder-analysis` separates facts, accounts, interpretations, and hypotheses, and includes the user's own contribution.
- Judgment principles in `AGENTS.md` and `CLAUDE.md` state the same rules in a short form for agents that do not load skills.

## What this plugin does not do

- It does not fork or edit pstack.
- It does not replace poteto-mode, architect, arena, or interrogate.
- It does not add scripts, subagent orchestration, or a checklist the agent must print.
- It stays usable when pstack is absent. Each skill is a standalone `SKILL.md`.

## Reuse considered

- [l4ci/latticework](https://github.com/l4ci/latticework) `stakeholder-analysis` is MIT. It fans out one analyst per stakeholder and writes a long engagement report. That duplicates pstack swarm and adds analysis cost. Not copied.
- [HoangTheQuyen/think-better](https://github.com/HoangTheQuyen/think-better) `make-decision` is MIT. It bundles many frameworks, bias lists, and a scoring script. That is larger than the gap. Not copied.
