---
title: "ChrisWiles/claude-code-showcase — hooks・スキル・エージェント・Actionsを揃えた設定実例集"
url: "https://github.com/ChrisWiles/claude-code-showcase"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["claude-code-showcase", "設定実例", "Hooks", "Skills", "GitHub Actions", "コードレビュー", "Claude Code", "Stars約0.6万"]
source: "user"
source_name: "GitHub / Chris Wiles"
added_date: "2026-12-16"
space_id: 184
---

# ChrisWiles/claude-code-showcase — hooks・スキル・エージェント・Actionsを揃えた設定実例集

## 概要

実プロジェクトの Claude Code 設定をそのまま公開した包括的な実例リポジトリ（Stars約6,088、2026-12-16時点）。CLAUDE.md、settings.json の hooks、スキル、専門エージェント、スラッシュコマンド、MCP設定に加え、GitHub Actions のワークフロー（PR自動レビュー、月次ドキュメント同期、週次コード品質レビュー、隔週の依存関係監査）までを一式で示す。設定リファレンスとして各要素の書式・応答形式・終了コードまで解説しており、「実務のハーネス一式がファイルとしてどう見えるか」の見本になる。

## 要点

- 品質ゲートを hooks で自動化: コード整形、テストファイル変更時のテスト実行、TypeScript型チェック、mainブランチへの編集ブロック。カスタムESLintルール含む lint 自動化も示す
- スキル評価の仕組みが特徴的: UserPromptSubmit フックでプロンプトを解析し、キーワード・ファイルパス・意図パターンから有効化すべきスキルを自動提案する（skill-eval）
- レビューは二段構え: 変更後に詳細チェックリスト（TypeScript strict、エラー処理、ローディング状態、mutationパターン等）で走る code review エージェントと、PR時の GitHub Action による全体レビュー
- 定時ワークフローで保守も自動化: 月次ドキュメント同期（直近1か月のコミットと文書の整合確認）、週次コード品質（ランダムなディレクトリをレビューして自動修正）、隔週の依存関係監査（テスト検証付き安全更新）
- 設定リファレンスが厚い: CLAUDE.mdの配置優先順位、hooksのイベント・応答JSON・終了コード（0=成功、2=PreToolUseのブロック）、MCPの .mcp.json 書式、LSP連携、アンチパターン集まで網羅

## リファレンス

- [リポジトリ（ChrisWiles/claude-code-showcase）](https://github.com/ChrisWiles/claude-code-showcase)

## 元情報

- https://github.com/ChrisWiles/claude-code-showcase
