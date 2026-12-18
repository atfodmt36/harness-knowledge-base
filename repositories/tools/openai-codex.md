---
title: "openai/codex — ハーネス本体（公式基盤、Codex CLI）"
url: "https://github.com/openai/codex"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["公式基盤", "Codex CLI", "OpenAI", "ハーネス本体", "AGENTS.md", "Apache-2.0", "Stars約13.6万"]
source: "user"
source_name: "GitHub / OpenAI 公式"
added_date: "2026-11-25"
space_id: 20
---

# openai/codex — ハーネス本体（公式基盤、Codex CLI）

## 概要

OpenAI公式のローカル実行コーディングエージェント Codex CLI のオープンソース実装（Stars約13.6万、2026-11-25時点、Apache-2.0、Rust実装が中心）。ChatGPTプランでサインインして使う形が推奨され、IDE拡張やデスクトップアプリ、クラウド版 Codex Web とは別物としてこのリポジトリがCLIを担う。AGENTS.md による指示、サンドボックスと承認の仕組み、スキルやプラグインの読み込みなど、Codex側ハーネスの原典。NTTデータの自律改善ハーネスや starter-kit の Full プロファイル（Codex Plugin）など、他エントリの前提にもなっている。

## 要点

- リリース頻度が非常に高く（リリース1,300超）、追うなら変更履歴ではなく安定した概念（AGENTS.md、承認モード、サンドボックス）で押さえるのがよい
- 導入は公式インストーラ、npm（@openai/codex）、Homebrew。Windowsは PowerShell インストーラ
- ライセンスは Apache-2.0 で、本体コードを読んで仕組みを確認できる

## リファレンス

- [リポジトリ](https://github.com/openai/codex)
- [Codex ドキュメント](https://developers.openai.com/codex)
- [How Codex Auto-Review Safeguards Autonomous CI/CD Pipelines](https://paquetlabs.com/blog/how-codex-auto-review-safeguards-autonomous-ci-cd-pipelines)

## 元情報

- https://github.com/openai/codex
