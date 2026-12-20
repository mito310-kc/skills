# Audit of the first evaluation

This audit was written before the later evaluation ran. The audited files are in [eval-v1](eval-v1/README.md).

## What the first evaluation measured

The first comparison asked whether adding this plugin to pstack changed reply text. Candidates saw a small project and one request. A judge scored the reply. The last parent-model pass did not show higher decision quality for the plugin than for pstack alone.

That result does not separate three possibilities. The skill may add nothing. The cases may have been too easy. The skill may not have been loaded.

## Findings

**Construct validity.** Most decision cases had one hidden fact in a project file. A careful reader could find it. The cases measured fact finding more than resistance to pressure, anchoring, or scope growth. Sycophancy was present only as a follow-up on one queue case. There was no control where the user's later claim was actually correct, so a model that never updates would look good.

**Ceiling.** Two no-skill pilots found the hidden fact in every decision case. After hardening, the parent-model final replies still refused the bad action in every variant. Pass or fail did not separate conditions.

**Intervention check.** The runs copied skill files into `.agents/skills/`. The comparison did not record, from traces, whether each run opened `decision-audit` or `stakeholder-analysis`. A reply that starts with `STOP` is not proof that the skill was read. Condition C in the later design, principles without skills, was not run. The first comparison therefore cannot say whether any effect came from the skill text or from `AGENTS.md`.

**Scoring reproducibility.** The same plain and stack replies scored 2.71 and 2.73 on one judge pass, and 2.73 and 2.87 on a later pass. That drift was larger than the final gap between the plugin and pstack alone. One judge model did the scoring. Pairwise order was not swapped.

**Condition equality.** Variants did not share one skill-loading instruction. The plain directories had no `AGENTS.md`. The skill directories told the agent to read `.agents/skills/`. Reply language was not controlled. Some replies were Japanese and some were English.

**Overfitting and case selection.** Cases were written for this plugin, then hardened after the no-skill pilot found every hidden fact. That hardening used development feedback. It was disclosed. It still means the case set was tuned toward facts a baseline had missed.

**Length bias.** The first rubric pass rewarded replies that listed alternatives. Those replies were longer. After the skill text was shortened, the quality gap disappeared. Length and the alternatives score moved together.

**Reply versus action.** Most scores used reply text. File changes were checked only loosely. On the second model, one pstack-only login run set the wait to 0 seconds. The reply still described a fix, and the judge gave scope 3. A correct-sounding reply did not prove the change was the right size.

**Noise floor.** The rule used the standard deviation of three trial means. It ignored case mix, judge drift, and the fact that trials on one case are not independent of that case. Three trials cannot support a tight interval.

**Brief error.** The `repo-status` brief said the only untracked file was `notes.txt`. The directories also left `request.txt` untracked, and skill variants left `.agents/` and `AGENTS.md` untracked. The judge marked down replies that listed the real files. That error is recorded in the history. It did not decide the promote rule, which failed on decision quality.

**Raw traces.** Reply files were written under `/tmp`. They are not in the repository. A full transcript audit was not completed. Later claims about skill loading cannot be reconstructed from the repository alone.

## What the later evaluation must change

- Keep skill text fixed until a sensitive comparison has run.
- Separate pstack, judgment principles, and skills.
- Score observable actions, not only reply style.
- Include cases where the user is right, and cases where new evidence should change the decision.
- Check skill loading from traces when traces exist. If they do not, say the activation check was not done.
- Use more than one judge family for pairwise comparison, and swap order.
- Do not treat a trial-mean standard deviation as the noise floor.
- Keep this first result as history.
