---
title: "How to Build an AI-Powered Code Review Bot with GitHub Action, Slack, and LLMs"
url: "https://dev.to/cuongnp/how-to-build-an-ai-powered-code-review-bot-with-github-action-slack-and-llms-3iik"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["AI駆動開発", "コードレビュー", "GitHub Actions", "CI/CD", "LLM", "Slack"]
source: "auto"
source_name: "dev.to"
added_date: "2026-12-08"
space_id: 129
---

# How to Build an AI-Powered Code Review Bot with GitHub Action, Slack, and LLMs

## 概要

PRレビューの時間不足やフィードバックのばらつきを解消するため、GitHub Actions、Slack、LLMを組み合わせたAIコードレビューボットを構築する手順を解説した記事である。PR作成・更新時にワークフローを起動して差分を取得し、LLMによるレビューを実行して結果をSlackへ通知する一連の自動化を示す。あわせて、インタラクティブボタンを持つSlack連携のためにNode.js/Expressのバックエンドを用意し、GitHubとSlackとバックエンドを接続する構成を説明している。

## 要点

- GitHub Actionsのワークフローcode-review.ymlをpull_requestのopened／synchronize／reopenedで起動し、PRごとにAIレビューを自動実行する構成を示す
- ベースブランチをfetchしてgit diff origin/<base>...HEAD --unified=3で差分を取得し、PR番号・リポジトリ情報とともに環境変数でsrc/services/reviewRunner.jsへ渡してLLMにレビューさせる
- 権限はcontents: read、pull-requests: write、actions: read、issues: readに絞り、OPENAI_API_KEYとSLACK_BOT_TOKENはリポジトリSecretsで管理する
- 実行環境はactions/checkout@v4（fetch-depth: 0）とactions/setup-node@v4のNode.js 18で構築し、npm ciで依存関係を入れる
- レビュー結果の要約をSlackへ送り、インタラクティブボタン付きで扱えるようにNode.js/ExpressのバックエンドでGitHub・Slack・LLMを連携させる
- LLMはOpenAIを例としつつGeminiなど他プロバイダへの置き換えも想定しており、特定モデルに固定しない設計にしている

## リファレンス

- [How to Build an AI-Powered Code Review Bot with GitHub Action, Slack, and LLMs - DEV Community](https://dev.to/cuongnp/how-to-build-an-ai-powered-code-review-bot-with-github-action-slack-and-llms-3iik)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [Slack API](https://api.slack.com/)

## 元情報

- https://dev.to/cuongnp/how-to-build-an-ai-powered-code-review-bot-with-github-action-slack-and-llms-3iik
