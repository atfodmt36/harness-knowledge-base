---
title: "gotalab/cc-sdd — 承認済み仕様を長時間自律実装へ変えるSDDハーネス（Kiro互換）"
url: "https://github.com/gotalab/cc-sdd"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["仕様駆動開発", "SDD", "Kiro", "Agent Skills", "自律実装", "独立レビュー", "テスト駆動開発", "Stars約3,800"]
source: "user"
source_name: "GitHub / gotalab"
added_date: "2026-12-09"
space_id: 137
---

# gotalab/cc-sdd — 承認済み仕様を長時間自律実装へ変えるSDDハーネス（Kiro互換）

## 概要

AWS Kiroの仕様駆動開発を下敷きに、承認済み仕様を長時間の自律実装へつなぐ最小構成のSDDハーネス（Stars 3,799、2026-12-09時点、MIT、日本の開発者gotalab作）。npx cc-sdd@latest 一発で17種のAgent Skillsを導入し、Claude Code・Codex（安定）からCursor・Copilot・OpenCode・Gemini CLI・Antigravity（ベータ）まで8エージェントで同じスキルセットが動く。v3.0で入口 /kiro-discovery が作業を「既存仕様の拡張／仕様なし実装／新規仕様／複数仕様への分解」へ振り分け、儀式の量自体をルーティング結果にする。既存のKiro仕様と互換で、IDEロックインからの出口にもなる。

## 要点

- タスクごとの独立レビュー: /kiro-impl はネイティブサブエージェントがある環境ではタスクごとに新しい実装役（TDDのRED→GREEN、フィーチャーフラグ裏）＋独立レビュアー＋詰まった時の自動デバッグを回し、無い環境ではインライン実行に落とす
- 境界ファーストの仕様規律: design.mdのFile Structure Planがタスク境界を決め、タスクに _Boundary:_ と _Depends:_ を注記。レビューはスタイルでなく境界違反を見る
- 仕様は命令書でなく契約: コードが正本で、仕様は部品間の境界を明示するものと位置付ける。人間はフェーズゲートで契約を承認する
- 複数仕様の一括生成: /kiro-spec-batch がロードマップを依存ウェーブ単位で複数仕様に分解し、仕様間の矛盾・責務重複・インターフェース不一致を横断レビューする
- 状態はファイルに残す: brief.md / roadmap.md / tasks.md の Implementation Notes で学びを伝播し、中断後の再開を可能にする

## リファレンス

- [リポジトリ](https://github.com/gotalab/cc-sdd)
- [解説記事（tomrochette.com、Stars推移と位置付け）](https://blog.tomrochette.com/agents/spec-driven-development/cc-sdd/)

## 元情報

- https://github.com/gotalab/cc-sdd
