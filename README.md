# decision-support

This plugin adds two skills and a short set of judgment rules. Use them when a request asks for a consequential action, or when a people problem is described from one side. pstack can stay installed. This plugin does not replace it.

## Remember first

1. Load the plugin, or copy `skills/` into the agent's skill directory.
2. Use `decision-audit` before designing a solution whose necessity is unsettled.
3. Use `stakeholder-analysis` when the request depends on other people's goals, authority, or accounts.
4. Skip both skills for a factual question and for execution of a decision that is already settled.

Read the install section on first use. After that, open the section for the agent you use.

## Install

### Cursor

Import this repository as a plugin marketplace, or copy the repository into a local plugin directory. The Cursor manifest is `.cursor-plugin/plugin.json`. Project skills can also live in `.agents/skills/` or `.cursor/skills/`.

Cursor plugin install was not run in the environment that built this repository. Treat Cursor install as unverified.

### Codex

Add the repository marketplace, or copy each skill directory to `.agents/skills/<skill-name>/`. The portable manifest is the root `plugin.json`. `.codex-plugin/plugin.json` is the compatibility fallback.

Codex was not run here. Treat Codex support as unverified.

### GitHub Copilot

Project skills can live in `.github/skills/`, `.claude/skills/`, or `.agents/skills/`. The marketplace catalog is `.github/plugin/marketplace.json`. The portable plugin manifest is the root `plugin.json`.

Copilot CLI was not run here. Treat Copilot support as unverified.

### Claude Code

```bash
/plugin marketplace add mito310-kc/skills
/plugin install decision-support@mito310-kc-skills
```

Project skills can also live in `.claude/skills/<skill-name>/SKILL.md`. Claude Code reads `CLAUDE.md`.

Claude Code was not run here. Treat Claude Code support as unverified.

## Skills

`decision-audit` decides whether a consequential action should proceed. It returns one of `PROCEED`, `REDUCE`, `VALIDATE`, `DEFER`, or `STOP`.

`stakeholder-analysis` separates observed facts, each party's account, interpretations, and hypotheses. It includes the chance that the user's own actions keep the problem in place.

Both skills skip simple questions and agreed implementation work. They do not print a filled checklist.

## Judgment rules

`AGENTS.md` and `CLAUDE.md` contain the same short rules. Copy `principles/judgment.md` into another repository when you want the rules without the plugin.

## pstack

pstack already covers small diffs, late premise checks after failed fixes, design sketches, and adversarial review. The overlap note is [docs/pstack-overlap.md](docs/pstack-overlap.md).

## Checks

```bash
python3 scripts/validate_plugin.py
```

Compatibility status is in [docs/compatibility.md](docs/compatibility.md). The first evaluation is kept as history in [docs/eval-v1](docs/eval-v1/README.md). The second evaluation is kept as history in [docs/eval-v2](docs/eval-v2/README.md). The current gate protocol is [docs/eval-gate-protocol.md](docs/eval-gate-protocol.md). Gate 1 is in [docs/eval-gate1.md](docs/eval-gate1.md). Gate 2 and the recommendation are in [docs/eval-gate2.md](docs/eval-gate2.md). The recommendation is to keep pstack only. The skills are not formally adopted, and they are not deleted in this pull request.

## License

MIT. See [LICENSE](LICENSE).
