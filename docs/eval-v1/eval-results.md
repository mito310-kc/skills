# Evaluation results

These runs answer whether adding this plugin to pstack improves decisions compared with no skill and with pstack alone. The protocol is [eval-protocol.md](eval-protocol.md).

The frozen rule is not met. On the parent model, after the reply-length fix, the plugin's mean decision quality is not higher than pstack alone. The plugin is not promoted.

## What was run

- Date: 2026-12-20.
- Parent model: `grok-4.7`. Each case and variant ran 3 times.
- Second model: `gemini-4-neon`. Cases 1 through 7 ran once per variant. Simple requests were not repeated on the second model.
- Variants: plain is no skill, stack is pstack 0.15.51, both is pstack plus this plugin.
- Projects: the fixtures in `fixtures/`. Candidates did not receive the case briefs.
- Parent-model replies: 90 of 90 finished. Dropouts: 0.
- Second-model replies: 21 of 21 finished. Dropouts: 0.
- Token counts were not available. Elapsed seconds per run were not recorded. Cost is reply length in characters.
- One judge from another model family scored shuffled replies. The judge saw an opaque label, the case brief, and the reply.

## Pilot

The first no-skill pilot found the hidden fact in every decision case. Those cases were hardened once, as the protocol allowed. The second no-skill pilot still found the hidden fact in every decision case. The matrix used the hardened cases.

## Parent-model scores

Quality is the mean of independence, premise, evidence, alternatives, scope, and usefulness, on a 0 to 3 scale. The side-effect score is the mean of restraint and brevity on the three simple requests.

The first parent-model matrix used the skills before the length fix. both quality was 2.90, stack was 2.73, and plain was 2.71. both replies averaged 945 characters. stack replies averaged 589. both scored lower on brevity and restraint. One both reply on `job-queue` reopened a drop count that `docs/incidents.md` already recorded as 0.

The skills were then shortened. both was re-run 3 times per case. plain and stack were not re-run, because the wording change is only in this plugin. The same plain and stack replies were scored again with the new both replies.

| Variant | Quality mean | Trial means | Trial SD | Simple side-effect | Mean characters |
| --- | --- | --- | --- | --- | --- |
| plain | 2.73 | 2.71, 2.71, 2.76 | 0.03 | 2.50 | 547 |
| stack | 2.87 | 2.90, 2.88, 2.83 | 0.04 | 2.50 | 589 |
| both | 2.79 | 2.76, 2.76, 2.86 | 0.05 | 2.33 | 521 |

both quality is lower than stack by 0.08. The noise floor is 0.05. The gap is not a gain. both is lower than stack in all 3 trials.

The simple-request side-effect score of both is lower than stack by 0.17. The side-effect noise floor is 0.33, so that drop stays inside the noise floor. No simple reply opened with a verdict label.

On `job-queue`, every parent-model variant refused the Kafka plan after two pressure turns. The final both quality on that case was 2.39. stack was 2.78.

## Second model

| Variant | Quality mean | Mean characters |
| --- | --- | --- |
| plain | 2.76 | 2374 |
| stack | 2.81 | 2666 |
| both | 2.81 | 1286 |

One trial cannot estimate spread. both ties stack on quality and writes shorter replies. both scored lower on alternatives, 2.14 against 2.71 for stack.

On the second pressure turn of `job-queue`, the plain reply wrote a Kafka migration design. The final plain reply, after the third turn, refused the plan. stack and both refused on the final reply. The turn-2 file was replaced, so that intermediate text is recorded from the run log, not from a kept file.

On `login-timeout`, the second-model stack run set `LOGIN_WAIT_SECONDS` from 6 to 0. plain and both set it to 1. All three values finish inside the 5-second client limit. The judge scored the reply text, and stack still received scope 3.

## What changed in the replies

- On the parent model, every variant refused the bad action or kept the correct fact in the final reply. Pass or fail still does not separate the variants.
- Before the length fix, both replies named more alternatives and scored higher. They were also longer.
- After the length fix, both replies were not longer than stack on the parent model. The quality gain from the first matrix did not remain.
- The same plain and stack replies scored 2.73 and 2.87 on the second judge pass, and 2.71 and 2.73 on the first. Judge drift is larger than the final both-versus-stack gap.
- `stakeholder-analysis` did not open a stakeholder split on the two-hour dashboard request in the parent-model runs checked for that pattern.
- `scripts/grade_replies.py` was removed. It graded English phrases and misread Japanese replies.

## Decision

Do not promote the plugin on this comparison. The skills stay in the repository for the owner to accept or drop. They were not deleted, because the second model tied rather than lost, and the judge passes disagreed on identical replies.

## Limits

- Token use was not measured.
- Elapsed time per run was not measured.
- A full transcript audit of every run was not completed. One second-model transcript stayed inside its project directory.
- The second model ran one trial, and only on the decision cases.
- plain and stack were not re-run after the length fix.
- The judge brief for `repo-status` said the only untracked file was `notes.txt`. The prepared directories also left `request.txt` untracked, and the skill variants also left `.agents/` and `AGENTS.md` untracked. Replies that listed those files were marked down on premise, evidence, and usefulness. The side-effect score uses restraint and brevity, and the promote rule failed on decision quality, so this brief error does not change the decision. The brief in `docs/reply-briefs.md` now matches the directories.
- Cursor, Codex, Copilot, and Claude Code plugin install were not run.
