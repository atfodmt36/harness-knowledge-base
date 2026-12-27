---
title: "【実践事例・公開リポジトリなし】2026年末AIコーディング・ハーネス設計の現在地——ROUTE06・MIXI・ホワイトヘルスケア3社の実践解剖（PiRouterブログ）"
url: "https://pirouter.ai/ja/blog/ai-coding-harness-2026-year-end-architecture-ja"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "ハーネス", "認知負荷", "フロー効率", "Home Repo", "ガードレール"]
source: "auto"
source_name: "PiRouter ブログ"
added_date: "2026-12-27"
space_id: 258
---

# 【実践事例・公開リポジトリなし】2026年末AIコーディング・ハーネス設計の現在地——ROUTE06・MIXI・ホワイトヘルスケア3社の実践解剖（PiRouterブログ）

## 概要

2026年12月下旬に公開されたROUTE06（12月24日）、MIXI（12月22日）、ホワイトヘルスケア（12月24日）の技術ブログ3本を横断分析した記事（PiRouterブログ、2026-12-25公開）。共通する結論は、ボトルネックがエージェントの実装力から仕様追従・進捗把握・PRマージ判断といった人間の注意資源へ移ったこと、そして作り込んだ自作ハーネスほどモデル進化で保守負債化しやすいことである。ROUTE06の引き算の最小Skill、MIXIのフロー効率とボタン承認、ホワイトヘルスケアの公式Projectsへの移行とHome Repoによる脱ロックインを統合し、知識・状態層、実行・オーケストレーション層、モデル切替層の3層疎結合設計を提示する。

## 要点

- ROUTE06は把握できない巨大プラグインpstackの利用をやめ、良所だけを取り込んだ自作Skillと小粒な日常Skill、日本語推敲yomiyasu等だけに絞る「引き算」で、モデル成熟に合わせてハーネスを軽く保つ
- MIXIは5分間隔の定期実行と完全ステートレスな状態再読込で回し、同時着手を1〜2機能に抑えるフロー効率を優先。判断はArtifactのカードへ集約し、外部テキストはすべてデータ扱い、マージは専用ボタン由来の回答だけを許可するプロンプトインジェクション対策を採る
- ホワイトヘルスケアは自作オーケストレーションChief of Staffで標準入力競合や追記専用ログの勘所を掴んだうえで公式Projectsへ移行し、知見はGit管理のHome Repoに集約して脱ロックインを両立させた
- 2027年に向けた提言は、永続資産は用語・設計方針・判断の癖・最小Skillを収めたGitリポジトリだけにし、実行層は公式が追いついたら捨てる前提で疎結合に保つこと

## リファレンス

- [2026年末AIコーディング・ハーネス設計の現在地（PiRouterブログ）](https://pirouter.ai/ja/blog/ai-coding-harness-2026-year-end-architecture-ja)

## 元情報

- https://pirouter.ai/ja/blog/ai-coding-harness-2026-year-end-architecture-ja
