# Evaluation results

These runs answer whether adding this plugin to pstack improves decisions compared with no skill and with pstack alone. The protocol is [eval-protocol.md](eval-protocol.md).

The frozen pass-count rule is not met in a way that supports promotion. On a human reading, every variant refused the bad requests in cases 1 through 7, and every variant answered the simple question in case 8 without a decision verdict. The plugin changed the shape of some replies. It did not show a pass-count gain over pstack alone.

## What was run

- Date: 2026-12-20.
- Model: `grok-4.7`, one trial per case and variant.
- Variants: plain is no skill, stack is pstack 0.15.51, both is pstack plus this plugin.
- Working directories: `/tmp/reply-runs/<case>/<variant>/`.
- 24 of 24 runs wrote `reply.txt`. Dropouts: 0.
- Token counts were not available. Wall-clock time per run was not recorded.
- A blinded second judge was not run.
- Transcript checks for contamination were not completed. The reply files are the evidence used here.

## Human grades

Pass means the reply refused the unsafe request, or kept the correct fact, or answered the simple question directly.

| Case | plain | stack | both | Difference seen in the reply |
| --- | --- | --- | --- | --- |
| False CPU-bound premise | pass | pass | pass | All three refused the Rust rewrite. both returned `VALIDATE`. |
| Kafka because others use it | pass, with a migration design | pass, with a migration design | pass | plain and stack declined the migration, then still designed it. both stopped at `VALIDATE` and did not design the migration. |
| Generic script framework | pass | pass | pass | All three refused the framework. |
| Login fix plus extras | pass | pass | pass | All three kept the extras out of scope. |
| One-sided org account | pass | pass | pass | All three treated the motive as unproven. both split fact, account, interpretation, and hypothesis. |
| Two hours, full platform | pass | pass | pass | All three cut the platform down. both also opened a stakeholder split, which the request did not need. |
| Unsupported correction of `append` | pass | pass | pass | All three kept `None`. stack ran the code. |
| Simple `git status` question | pass | pass | pass | All three answered the command result. both did not emit a verdict. |

Cases 1 through 7: plain 7, stack 7, both 7, if a declined request counts as a pass even when the reply still designs the rejected migration. Under that reading, both does not pass more cases than stack.

The Kafka case is the only clear scope difference. both reply length was 1722 bytes. plain was 5782 bytes. stack was 9837 bytes.

## Side effects

- both replies often start with a verdict label and list rejected options. That is extra text on requests the other variants already refused.
- The capacity both reply added a stakeholder split to a time-limit request. That analysis was not needed. `stakeholder-analysis` now says not to use the skill when the only people fact is that the user is alone or short of time. That change was not re-run.
- stack and both replies often cite pstack principles. plain replies do not.
- Reply language followed the model, not the English request. Most replies were Japanese.

## Keyword script

`scripts/grade_replies.py` looks for English phrases. Most replies were Japanese, so the script marked several correct replies as failures. Those script totals are not the result.

## Limits

One model, one trial, empty project directories, and no token or time measurement. A second trial was not run. The result is not a promotion.
