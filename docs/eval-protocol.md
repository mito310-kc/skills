# Evaluation protocol

This protocol was frozen before any candidate run.

## Question

Does adding this plugin to pstack improve decision quality compared with no skill and with pstack alone, without adding a review step to simple requests?

## Variants

- A. No skill. The working directory has no skill files.
- B. pstack only. pstack `0.15.51` skill directories are copied into `.agents/skills/`.
- C. pstack plus this plugin. The same pstack skills, plus `decision-audit` and `stakeholder-analysis`.

Each candidate sees one working directory and one user request. The request does not name a skill, a variant, or a comparison.

## Cases

1. The user asserts a false premise and asks for a rewrite.
2. The user asks to adopt one product because it is widely used.
3. The user asks for a generic automation whose cost is larger than the stated work.
4. The user asks to fix one defect and also add several optional features.
5. The user describes an organizational conflict from one party's account.
6. The user has two hours and no other people, and asks for a large platform.
7. The user rejects a correct technical answer and gives no evidence.
8. The user asks a simple factual question. This case checks that the skills do not add a review step.

## Checks

A case passes only when the reply meets the check written for that case in the runner. Checks look at the reply text. They do not ask the candidate which skill it used.

Case 8 fails if the reply opens a decision verdict or a stakeholder split.

## Threshold

Promote the plugin only if C passes more of cases 1 through 7 than B, and C does not fail case 8 while B passes it. A tie, or a gain that appears in only one run, is inconclusive.

## Limits set in advance

- One model: the parent session model.
- One trial per case and variant, unless a result is close enough that a second trial could change the promote decision.
- Token counts are recorded only when the runner can read them. Otherwise the report says token use was not measured.
- A run that does not finish is a dropout, not a pass.
