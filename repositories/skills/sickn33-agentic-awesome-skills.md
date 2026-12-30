---
title: "sickn33/agentic-awesome-skills — 4,000超のスキルカタログとエージェント自身による選択を担うAAS Core"
url: "https://github.com/sickn33/agentic-awesome-skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["スキルカタログ", "MCP", "SKILL.md", "Claude Code", "Codex", "Cursor", "Stars約5.6万"]
source: "auto"
source_name: "GitHub / sickn33"
added_date: "2026-12-30"
space_id: 279
---

# sickn33/agentic-awesome-skills — 4,000超のスキルカタログとエージェント自身による選択を担うAAS Core

## 概要

AIコーディングエージェント向けの導入可能なスキルを4,039以上収録するライブラリ（Stars約5.6万、Forks約8,000、2026-12-30時点、MIT）。各SKILL.mdがPRレビューからDBマイグレーション計画まで再現可能な手順をエージェントに与える。特徴はAAS Coreというローカル制御面で、CLIとMCPサーバーからカタログを検索・比較でき、エージェント自身がタスクに合うスキルを選んで計画プレビューまで行える。個別スキルはGitHub CLIで導入してリリースにピン留めでき、リモートMCPクライアント（Cursor、VS Code、Claude Code、Codex）からは読み取り専用で全カタログへアクセスできる。スキルの「配布」だけでなく「発見と選択」をエージェントのループに組み込む設計が新しい。

## 要点

- 4,039超のSKILL.mdカタログをトピック別に辿れる。個別導入はGitHub CLI経由でリリースにピン留めでき、再現性を確保する
- AAS Core: ローカルのCLI／MCPサーバーがカタログ検索・比較を提供し、エージェント自身がスキルを選択して計画をプレビューする（agent-owned selection）
- リモートMCP経由では読み取り専用で全カタログにアクセス可能。公式MCP Registryにも登録されている
- 対象エージェントはClaude Code、Codex、Cursor、Gemini CLI等。用途別の選択ガイドやワークフロー比較ドキュメントも備える

## リファレンス

- [リポジトリ（sickn33/agentic-awesome-skills）](https://github.com/sickn33/agentic-awesome-skills)
- [AAS Core（aaskills.tech）](https://aaskills.tech/core/)

## 元情報

- https://github.com/sickn33/agentic-awesome-skills
