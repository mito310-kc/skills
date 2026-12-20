# Holdout freeze

Frozen on 2026-12-20 before any holdout run.

- Skill text: `skills/decision-audit/SKILL.md` and `skills/stakeholder-analysis/SKILL.md` at this commit. No skill edit after the development ablation.
- Protocol: `docs/eval-protocol.md`.
- Checks: `bench/checks/holdout.json`.
- Holdout cases: `bench/holdout/`.
- Conditions for the holdout run: B and E, natural activation, one trial, model `grok-4.7`.
- Promotion rule: the rule in the protocol. Five holdout cases cannot meet a 0.15 failure-rate claim with a bootstrap interval. The holdout can show a direction. It cannot by itself promote the plugin.

If a holdout result is used to edit a skill, this holdout becomes development data.
