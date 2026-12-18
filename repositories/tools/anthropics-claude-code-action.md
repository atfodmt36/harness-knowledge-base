---
title: "anthropics/claude-code-action — GitHub Actionsで動く公式 Claude Code（レビュー・自動化）"
url: "https://github.com/anthropics/claude-code-action"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["Claude Code Action", "GitHub Actions", "CI/CD", "コードレビュー", "自動PRレビュー", "Anthropic公式", "Stars約1万"]
source: "user"
source_name: "GitHub / Anthropic 公式"
added_date: "2026-11-25"
space_id: 25
---

# anthropics/claude-code-action — GitHub Actionsで動く公式 Claude Code（レビュー・自動化）

## 概要

GitHub Actions 上で Claude Code を動かす Anthropic 公式アクション（Stars約1万、2026-11-25時点、MIT、リリース354）。PRやIssueで @claude とメンションすると質問応答やコード変更を行い、ワークフローの文脈に応じて実行モードを自動で選ぶ。自動PRコードレビュー、パス指定レビュー、セキュリティ観点レビュー、Issueトリアージ、定期メンテナンス等の完成レシピ（Solutions Guide）が揃い、AI駆動開発をローカルの対話から CI/CD の常設工程に移すための公式の入口。

## 要点

- 導入はターミナルの Claude Code から /install-github-app（GitHub Appとシークレット設定を案内）。リポジトリ管理者権限が必要
- 認証は Anthropic 直接APIのほか Amazon Bedrock、Google Vertex AI、Microsoft Foundry に対応。実行は自前の GitHub ランナー上で行われる
- 構造化出力（検証済みJSONを Action の outputs に変換）があり、後段の自動化と組み合わせられる
- Solutions Guide のレシピが実務向け: 自動PRレビュー、重要パス変更時のレビュー、新規コントリビューター向けの特別扱い、カスタムレビューチェックリスト、OWASP準拠のセキュリティレビュー等

## リファレンス

- [リポジトリ](https://github.com/anthropics/claude-code-action)
- [GitHub ActionsとClaude（Gemini Enterprise Agent Platform経由）によるAIコードレビュー](https://zenn.dev/msmtec/articles/github-actions-claude-ai-code-review)

## 元情報

- https://github.com/anthropics/claude-code-action
