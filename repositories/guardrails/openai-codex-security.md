---
title: "openai/codex-security — 脆弱性を見つけ、検証し、修正まで担う OpenAI 公式セキュリティエージェント"
url: "https://github.com/openai/codex-security"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["OpenAI公式", "Codex Security", "セキュリティ", "ガードレール", "CI/CD", "GitHub Actions", "検証", "Stars約1.4万"]
source: "user"
source_name: "GitHub / OpenAI 公式"
added_date: "2026-11-28"
space_id: 68
---

# openai/codex-security — 脆弱性を見つけ、検証し、修正まで担う OpenAI 公式セキュリティエージェント

## 概要

OpenAI公式のセキュリティスキャナ兼修正ツール（Stars約1.4万、2026-11-28時点、Apache-2.0）。パターンマッチ型の静的解析ではなく、プロジェクト固有の脅威モデルを作ってから走査し、候補所見を検証して誤検知を減らし、パッチ生成と既存修正の検証まで行う。使い方は Codex 内のセキュリティワークフロー、CLI／TypeScript SDK（@openai/codex-security）、GitHub Action の3経路。2026年7月のオープンソース化後、11月には GitHub Trending と Hacker News で再注目された。コストは API 従量で、Deep スキャンは Standard を繰り返して重複排除するため大規模リポジトリでは費用管理が要る。

## 要点

- エージェント型走査: 脅威モデル（データフロー、信頼境界、認証）を先に作ってから走査し、候補所見をサンドボックス等で検証してから報告する
- 対象はリポジトリ全体・指定パス・Git差分。Standard と Deep（Standardを繰り返し重複排除）の2モード
- 修正まで: パッチ生成、既存修正の検証、SECURITY.md の起草、脅威モデルの保存・エクスポート（SARIF/JSON/CSV）に対応
- 自動化: GitHub Action で週次走査などの CI 組み込みが可能。複数リポジトリの bulk-scan やコンテナ実行もある
- 注意: 実行はホスト型モデルへの API 呼び出しで従量課金。公式発表値として 120万コミット走査・高深刻度1万件超の検出が報じられているがベンダー公表値として扱うべき

## リファレンス

- [リポジトリ](https://github.com/openai/codex-security)
- [解説: Codex Security CLI（explainx.ai）](https://www.explainx.ai/blog/openai-codex-security-cli-sdk-open-source-july-2026)

## 元情報

- https://github.com/openai/codex-security
