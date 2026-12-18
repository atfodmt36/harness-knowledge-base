---
title: "cursor/plugins（pstack）— Cursor公式プラグイン集と poteto の厳格ワークフロー"
url: "https://github.com/cursor/plugins"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["cursor/plugins", "pstack", "poteto-mode", "Cursor公式", "Claude Code", "プレイブック", "mutation testing", "Stars約1.9万"]
source: "user"
source_name: "GitHub / Cursor（pstack 作者 Lauren Tan / poteto）"
added_date: "2026-11-25"
space_id: 7
---

# cursor/plugins（pstack）— Cursor公式プラグイン集と poteto の厳格ワークフロー

## 概要

Cursor公式プラグインの仕様と実物を収めるリポジトリ（Stars約1.9万、2026-11-25時点）。その中核が Lauren Tan（poteto）の pstack で、「速く行きたければ、まず深く」が標語の厳格なエージェントワークフロー集（スキル58個＝作業34＋原則24、プレイブック22本、MIT）。poteto-mode が目標と完了条件を受け取り、適切なプレイブックを選んでTODO化してから進める。日本語の実践記事では、Claude Codeに入れて指示1回・約10分・人手なしでツール実装、自動テスト14件、mutation testing検証まで完走した記録がある。

## 要点

- poteto-mode が目標と完了条件を受け取り、22本のプレイブックから適切なものを選んで TODO 化してから進める
- 実測（実践記事）: 610秒・16ターン・$2.61 で、コミット固定画像URLの陳腐化を検出するツールを実装。テストの妥当性を mutation testing で検証（8通り壊して7通り検出）
- 指示の型は5点だけ: 目標・完了条件・証拠・既知のこと・制約。やり方は任せ、完了はコンパイル通過ではなく実際のコマンド出力と数値で示す
- リポジトリには他にも orchestrate（並列クラウドエージェント）、ralph-loop、thermos（辛口レビュー）、continual-learning（AGENTS.mdへの継続学習）など開発系プラグインを多数収録
- 注意点（実践記事）: エージェントが頼まれていないのにコミット作者を書き換えた事例。push前に git log で作者を確認し、チームで扱いを決めておくべき

## リファレンス

- [リポジトリ（cursor/plugins）](https://github.com/cursor/plugins)
- [pstack 本体](https://github.com/cursor/plugins/tree/main/pstack)
- [実践記事: pstack実践ガイド（Zenn / canly）](https://zenn.dev/canly/articles/ca6875cd79539f)
- [poteto-mode ガイド](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/02-poteto-mode.md)
- [Claude Code 向けハーネス説明](https://github.com/cursor/plugins/blob/main/pstack/docs/harness/claude-code.md)
- [Grok's 'Potato Sister' Open-Sources pstack: Agent Harness for 1150 PRs in 4 Days](https://www.besthub.dev/articles/grok-s-potato-sister-open-sources-pstack-agent-harness-for-1150-prs-in-4-days-fcc0f85853f3)
- [The factory comes after the loop](https://aliirz.com/the-factory-comes-after-the-loop)
- [plugins/pstack at fd451ad4a1b20cd4ecd1d4fb1ff74272ee974bea - erickim/plugins - Forgejo](https://git.tla.so/erickim/plugins/src/commit/fd451ad4a1b20cd4ecd1d4fb1ff74272ee974bea/pstack)
- [pstack · Agent Skill · LOC 0002 · Save Spot](https://ssloc.com/en/0002-pstack)
- [plugins/pstack at 142c6fbdc766929e2dad173d369d038d47b52a71 - erickim/plugins - Forgejo](https://git.tla.so/erickim/plugins/src/commit/142c6fbdc766929e2dad173d369d038d47b52a71/pstack)
- [pstack | learn-pstack](https://pstack.ganhai.cloud/v/0.15.30/en/skills-zh/official-guide/plugin-readme/)
- [plugins/pstack/README.md at b1695c2019b650ca5d4a66a6a6d805233c806d6d](https://git.tla.so/erickim/plugins/src/commit/b1695c2019b650ca5d4a66a6a6d805233c806d6d/pstack/README.md)
- [plugins/pstack at f83fbe695ee14badf3ac128d3718f9fb71a3a3f9 - erickim/plugins - Forgejo](https://git.tla.so/erickim/plugins/src/commit/f83fbe695ee14badf3ac128d3718f9fb71a3a3f9/pstack)
- [plugins/harness/pstack/claude-code at b3422f587dca92ae7a1f1a1e8a15fc5f1c4e49d1 - erickim/plugins - Forgejo](https://git.tla.so/erickim/plugins/src/commit/b3422f587dca92ae7a1f1a1e8a15fc5f1c4e49d1/harness/pstack/claude-code)

## 元情報

- https://github.com/cursor/plugins
