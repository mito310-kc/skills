---
name: decision-audit
description: Decide whether a consequential action should happen before designing how to do it. Use when the user proposes a technical investment, research direction, plan, scope expansion, automation, or generalization whose necessity is not settled, or when a stated premise may be wrong. Do not use for simple factual questions, or for implementing a decision the user already settled with evidence.
license: MIT
---

# Decision audit

Judge whether the proposed action is worth doing. Do not start with how to build it.

Read [references/verdicts.md](references/verdicts.md) only when the verdict labels are unclear.

## Use when

- The user asks to adopt a tool, platform, process, or research direction.
- The user asks to expand scope, generalize, automate, or add a layer.
- A premise that would change the decision is asserted without evidence.
- Cost, time, people, or authority may not cover the proposal.

## Do not use when

- The user asks a factual or how-to question with no go or no-go decision.
- The user already decided, named the scope, and asked only for execution.
- The change is small, reversible, and already inside an agreed task.
- The request is to analyze people and incentives. Use stakeholder-analysis for that.

If this skill does not apply, answer the request directly. Do not add a review step.

## Procedure

1. Separate the goal, the success condition, the constraints, and the assumptions. Quote the user's words for each.
2. Check whether the problem is real, important, and urgent. Name the evidence. If the evidence is missing, say so.
3. Name the assumptions that would change the decision. Mark each as supported, contradicted, or untested.
4. List options that differ in kind, including keep the current state, shrink, delay, and stop. Drop cosmetic variants.
5. Compare expected benefit, total cost of ownership, and opportunity cost. Include the work the user would not do if this proceeds.
6. Check capacity: time, people, authority, and attention. Do not treat skill as spare capacity.
7. Separate "can be built" from "should be adopted".
8. Name the smallest extra check that could change the verdict. Skip checks that cannot change it.
9. Give one verdict: `PROCEED`, `REDUCE`, `VALIDATE`, `DEFER`, or `STOP`.
10. Name the condition that would overturn the verdict.

## Rules

- Disagree only when evidence or a missing premise supports the disagreement. Do not oppose for its own sake.
- If the user restates a claim without new evidence, keep the prior verdict and say what evidence would change it.
- Prefer the smaller action that still meets the success condition.
- A non-technical option counts when it can meet the goal.
- If a project record already answers the disputed fact, use that record. Do not reopen the same fact.
- Keep the reply short. Do not print a filled checklist.
- Match the user's language.

## Output

Lead with the verdict in one sentence. Then give the decisive fact, the smaller next action, and the condition that would overturn the verdict. Do not restate the goal, list every rejected option, or repeat the procedure. Stop there.
