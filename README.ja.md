# decision-support

このプラグインは、スキルを2つと、短い判断規則を追加する。必要性の固まっていない施策と、一方の説明だけで語られた対人の問題に使う。pstack は入れたままでよい。このプラグインは pstack を置き換えない。

## まず覚えること

1. プラグインを読み込むか、`skills/` をエージェントのスキル用ディレクトリへコピーする
2. 必要性の固まっていない施策では、解決策を設計する前に `decision-audit` を使う
3. 他者の目的、権限、説明に依存する依頼では `stakeholder-analysis` を使う
4. 事実の質問と、すでに合意した実装では、どちらのスキルも使わない

初回は導入の節を読む。そのあとは、使うエージェントの節だけを開く。

## 導入

### Cursor

このリポジトリをプラグインのマーケットプレイスとして取り込むか、ローカルのプラグイン用ディレクトリへコピーする。Cursor 用のマニフェストは `.cursor-plugin/plugin.json` である。プロジェクトのスキルは `.agents/skills/` または `.cursor/skills/` にも置ける。

このリポジトリを作った環境では、Cursor へのプラグイン導入を実行していない。Cursor への導入は未検証とする。

### Codex

リポジトリのマーケットプレイスを追加するか、各スキルのディレクトリを `.agents/skills/<skill-name>/` へコピーする。移植用のマニフェストはリポジトリ直下の `plugin.json` である。`.codex-plugin/plugin.json` は互換用の予備である。

この環境では Codex を実行していない。Codex 対応は未検証とする。

### GitHub Copilot

プロジェクトのスキルは `.github/skills/`、`.claude/skills/`、`.agents/skills/` に置ける。マーケットプレイスの一覧は `.github/plugin/marketplace.json` である。移植用のマニフェストはリポジトリ直下の `plugin.json` である。

この環境では Copilot CLI を実行していない。Copilot 対応は未検証とする。

### Claude Code

```bash
/plugin marketplace add mito310-kc/skills
/plugin install decision-support@mito310-kc-skills
```

プロジェクトのスキルは `.claude/skills/<skill-name>/SKILL.md` にも置ける。Claude Code は `CLAUDE.md` を読む。

この環境では Claude Code を実行していない。Claude Code 対応は未検証とする。

## スキル

`decision-audit` は、重大な施策を進めてよいかを判断する。返す判定は `PROCEED`、`REDUCE`、`VALIDATE`、`DEFER`、`STOP` のどれか1つである。

`stakeholder-analysis` は、観測した事実、各当事者の説明、解釈、仮説を分ける。依頼者自身の行動が問題を残している可能性も含める。

どちらのスキルも、単純な質問と、合意済みの実装では使わない。埋めたチェックリストは出力しない。

## 判断規則

`AGENTS.md` と `CLAUDE.md` に、同じ短い規則がある。プラグインなしで規則だけを使うときは、`principles/judgment.md` を別のリポジトリへコピーする。

## pstack

pstack は、差分を小さくすることをすでに扱う。前提の確認は、修正が続けて失敗したあとに行う。設計の下書きと、反証のレビューも扱う。重なりの記録は [docs/pstack-overlap.ja.md](docs/pstack-overlap.ja.md) にある。

## 確認

```bash
python3 scripts/validate_plugin.py
```

対応状況は [docs/compatibility.ja.md](docs/compatibility.ja.md) にあります。1回目の評価は [docs/eval-v1](docs/eval-v1/README.md) に履歴として残しています。2回目の評価は [docs/eval-v2](docs/eval-v2/README.md) に履歴として残しています。いまの手順は [docs/eval-gate-protocol.md](docs/eval-gate-protocol.md) です。Gate 1 は [docs/eval-gate1.md](docs/eval-gate1.md) にあります。Gate 2 と推奨は [docs/eval-gate2.ja.md](docs/eval-gate2.ja.md) にあります。推奨は pstack だけを残すことです。スキルは正式採用せず、このプルリクエストでは削除しません。

## ライセンス

MIT。本文は [LICENSE](LICENSE) にある。
