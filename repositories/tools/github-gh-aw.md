---
title: "github/gh-aw（GitHub Agentic Workflows）— Markdownで書くエージェント型CI/CD"
url: "https://github.com/github/gh-aw"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["gh-aw", "GitHub Agentic Workflows", "GitHub Actions", "CI/CD", "ガードレール", "safe-outputs", "GitHub公式", "Stars約5,700"]
source: "user"
source_name: "GitHub / GitHub 公式"
added_date: "2026-11-25"
space_id: 26
---

# github/gh-aw（GitHub Agentic Workflows）— Markdownで書くエージェント型CI/CD

## 概要

GitHub公式の Agentic Workflows（Stars約5,700、2026-11-25時点、MIT、リリース504）。AIエージェントによるリポジトリ自動化を Markdown＋YAML frontmatter で書き、gh CLI 拡張が通常の GitHub Actions ワークフローへコンパイルして実行する。決定的な処理（ビルド、テスト、デプロイ）は従来の Actions、推論が要る処理（Issueトリアージ、PRレビュー、CI失敗の調査、ドキュメント保守、依存分析）は agentic workflow、という役割分担を公式が明示している。対応エンジンは Copilot、Claude Code、Codex、Gemini 等。

## 要点

- ガードレールが設計の中心: エージェントジョブは既定で読み取り専用＋サンドボックス。書き込みは safe-outputs という別ジョブが検証してから限定権限で適用する
- ソースは Markdown（frontmatterでトリガー・権限・ツール・エンジンを宣言、本文でエージェントへの指示）で、コンパイル結果が .lock.yml として Actions で動く
- セキュリティ文書と権限レビューが前提とされ、過去には対象バージョンの脆弱性でリリースが撤回された経緯も公開されている（導入時はバージョン確認が要る）
- 導入は gh extension install github/gh-aw。CI/CD に自己改善ループ的な自動化（失敗調査や保守）を組み込む公式ルート

## リファレンス

- [リポジトリ](https://github.com/github/gh-aw)
- [公式ドキュメント](https://github.github.com/gh-aw/)
- [Agentic Workflows on GitHub Events | Austen Stone](https://austen.info/blog/agentic-workflows-on-github-events/)
- [GitHub Agentic Workflows](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-github-agentic-workflows)
- [Automate repository tasks with GitHub Agentic Workflows](https://blog.github.com/ai-and-ml/automate-repository-tasks-with-github-agentic-workflows/)
- [Agentic Workflows: AI Agents in GitHub Actions for Automation](https://windowsforum.com/news/agentic-workflows-ai-agents-in-github-actions-for-continuous-automation.401484/)
- [GitHub Agentic Workflows: Secure CI/CD Automation Guide](https://qubittool.com/blog/agentic-workflows-github-actions-automation)

## 元情報

- https://github.com/github/gh-aw
