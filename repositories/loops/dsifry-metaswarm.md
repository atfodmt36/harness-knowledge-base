---
title: "dsifry/metaswarm — 自己学習する多エージェント編成フレームワーク（TDD強制・品質ゲート付き）"
url: "https://github.com/dsifry/metaswarm"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["自己改善ループ", "ループエンジニアリング", "仕様駆動開発", "テスト駆動開発", "コードレビュー", "Claude Code", "Codex", "Stars約457"]
source: "user"
source_name: "GitHub / dsifry"
added_date: "2026-12-17"
space_id: 190
---

# dsifry/metaswarm — 自己学習する多エージェント編成フレームワーク（TDD強制・品質ゲート付き）

## 概要

Claude Code、Codex CLI、Gemini CLI、Antigravityに対応する自己改善型の多エージェント編成フレームワーク（Stars約457、2026-12-17時点、MIT）。実運用で数百PRを処理した編成システムの抽出で、31エージェントと15の編成スキルにより、Issueからマージ済みPRまでを10フェーズで回す。必須TDD、仕様駆動、多重レビューゲートを備え、各作業単位は IMPLEMENT→VALIDATE→ADVERSARIAL REVIEW→COMMIT の4フェーズループで進み、編成側はサブエージェントの自己申告を信用せず独立に検証する。作業後の振り返りで教訓を知識ベースへ戻す自己学習の仕組みを持つ。

## 要点

- 10フェーズワークフロー: 調査→計画（計画レビューゲート）→設計レビューゲート→作業単位分解→編成実行→最終レビュー→振り返りと指示レビュー→PR作成→PR Shepherd→完了
- 設計レビューは6専門エージェント（PM、アーキテクト、デザイナー、セキュリティ、UX、CTO）の並行レビューで、blocker指摘だけを上限10ラウンドまで回す
- 自己学習: レビュー指摘やビルド失敗からパターン・落とし穴・反パターンをJSONL知識ベースへ構造化して戻し、次のタスク開始時に priming する
- 書き手とレビュアーは別モデルにするクロスモデル敵対レビューを任意で使い、コストと独立性を両立
- 状態はGitネイティブなタスク管理（BEADS）に永続化され、文脈圧縮やセッション中断を跨いで再開できる

## リファレンス

- [リポジトリ（dsifry/metaswarm）](https://github.com/dsifry/metaswarm)

## 元情報

- https://github.com/dsifry/metaswarm
