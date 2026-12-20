# 対応状況

検証済みとは、この環境でその確認を実行したことを指す。未検証とは、ファイルは公開されている配置に合わせたが、そのエージェントでは動かしていないことを指す。

| 対象 | この環境で確かめたこと | 状態 |
| --- | --- | --- |
| ファイル | `python3 scripts/validate_plugin.py` が、マニフェスト、スキル名、説明、参照ファイルを確認する | 検証済み |
| Cursor | このセッションは Cursor のクラウドエージェントである。リポジトリ内のスキルファイルは読める。Cursor CLI、プラグイン導入、Agents Window はこの環境になかった | 未検証 |
| Codex | `codex` は入っていなかった。プラグインの読み込みは実行していない | 未検証 |
| GitHub Copilot | `copilot` は入っていなかった。プラグインの読み込みは実行していない | 未検証 |
| Claude Code | `claude` は入っていなかった。プラグインの読み込みは実行していない | 未検証 |

配置の根拠にした公開資料は次のとおり。

- Agent Skills の仕様。[agentskills.io specification](https://agentskills.io/specification)
- Agent Plugins 1.0。直下の `plugin.json` と `skills/<name>/SKILL.md`
- Cursor プラグイン。`.cursor-plugin/plugin.json`
- Claude Code プラグイン。`.claude-plugin/plugin.json`
- Codex の互換マニフェスト。`.codex-plugin/plugin.json`
- Copilot のマーケットプレイス一覧。`.github/plugin/marketplace.json`
