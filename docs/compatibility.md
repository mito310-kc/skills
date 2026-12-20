# Compatibility

Verified means this environment ran the check. Unverified means the files follow the published layout, and the agent was not run here.

| Agent | What was checked here | Status |
| --- | --- | --- |
| Files | `python3 scripts/validate_plugin.py` checks manifests, skill names, descriptions, and reference files. | Verified |
| Cursor | This session is a Cursor cloud agent. It can read the skill files in the repository. Cursor CLI, plugin install, and the Agents Window were not available. | Unverified |
| Codex | `codex` was not installed. Plugin load was not run. | Unverified |
| GitHub Copilot | `copilot` was not installed. Plugin load was not run. | Unverified |
| Claude Code | `claude` was not installed. Plugin load was not run. | Unverified |

Official layouts used:

- Agent Skills: [agentskills.io specification](https://agentskills.io/specification)
- Agent Plugins 1.0: root `plugin.json` and `skills/<name>/SKILL.md`
- Cursor plugin: `.cursor-plugin/plugin.json`
- Claude Code plugin: `.claude-plugin/plugin.json`
- Codex compatibility manifest: `.codex-plugin/plugin.json`
- Copilot marketplace catalog: `.github/plugin/marketplace.json`
