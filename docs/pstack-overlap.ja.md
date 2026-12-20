# pstack との重なり

出典は [cursor/plugins の pstack](https://github.com/cursor/plugins/tree/main/pstack) である。読んだコミットは `6e5454d3122958dd6a90e7299668a37cf2440ec3`、プラグインの版は `0.15.51`、読んだ日は 2026-12-20 である。

pstack は、開発作業の進め方を扱うプラグインである。スキルと原則は、作業を選んだあとの進め方を対象にする。重大な施策を進めてよいかは判断しない。対人の問題を、複数の当事者に分けて分析することもしない。

## pstack がすでに扱うこと

| pstack の要素 | すること | 残る不足 |
| --- | --- | --- |
| poteto-mode | 開発作業をプレイブックと原則へ振り分ける | 依頼された作業を進めてよいかは監査しない |
| architect | コードを書く前に型とモジュールの形を描く | 作ると決めたあとに始まる |
| arena | 同じ課題を並行して試し、良い部分を残す | 比べるのは解法であり、着手の可否ではない |
| interrogate | 変更や設計を壊しにいき、実行で示せた指摘だけを残す | すでにある成果物を見る |
| reframe | 専門用語を教え、説明を書き直す | 必要性、費用、実行余力は判断しない |
| Laziness Protocol | いちばん小さい変更を選ぶ | 課題を受けたあとに効く |
| Subtract Before You Add | 足す前に不要なものを除く | 維持、縮小、延期、撤退を判断の選択肢としては比べない |
| Attack the Premise | 同じ前提の修正が2回失敗したあとで、前提を試す | 失敗のあとで動く |
| Build the Lever | 作業をする道具、または作業を証明する道具を作る | その作業をすべきだと仮定している |
| Autonomy の「No is an acceptable answer」 | 率直に断ってよいとする | 証拠、代替案、費用、実行余力の手順はない |
| Never Block on the Human | 戻せる作業は先に進める | 目的を確かめる前に実行へ進みやすい |
| Prove It Works | 実際の成果物で確かめる | 確かめるのは実行であり、採用の妥当性ではない |

pstack の eval プレイブックは、このプラグインの評価方法として使う。このプラグインは、評価の進行役をもう一つ作らない。

## このプラグインが足すこと

- `decision-audit` は、必要性が固まっていないとき、解決策の設計より前に動く。返す判定は `PROCEED`、`REDUCE`、`VALIDATE`、`DEFER`、`STOP` である。
- `stakeholder-analysis` は、事実、説明、解釈、仮説を分け、依頼者自身の関与も含める。
- `AGENTS.md` と `CLAUDE.md` の判断規則は、スキルを読まないエージェント向けに、同じ規則を短く書く。

## このプラグインがしないこと

- pstack を複製したり書き換えたりしない。
- poteto-mode、architect、arena、interrogate を置き換えない。
- スクリプト、サブエージェントの進行、エージェントが印字するチェックリストを足さない。
- pstack がない環境でも使える。各スキルは単独の `SKILL.md` である。

## 再利用を検討したもの

- [l4ci/latticework](https://github.com/l4ci/latticework) の `stakeholder-analysis` は MIT である。当事者ごとに分析役を分け、長い関与計画を書く。pstack の swarm と重なり、分析の手間も増える。本文は使っていない。
- [HoangTheQuyen/think-better](https://github.com/HoangTheQuyen/think-better) の `make-decision` は MIT である。枠組み、バイアスの一覧、採点スクリプトをまとめて持つ。不足している範囲より大きい。本文は使っていない。
