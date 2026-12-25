---
title: "Build your own AI code review agent in CI"
url: "https://dev.to/lvndry/build-your-own-ai-code-review-agent-in-ci-4mai"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "service"
tags: ["コードレビュー", "GitHub Actions", "CI/CD", "AI駆動開発", "ガードレール", "ハーネス"]
source: "auto"
source_name: "dev.to"
added_date: "2026-12-25"
space_id: 241
---

# Build your own AI code review agent in CI

## 概要

サブスクリプション型のAIレビューサービスに頼らず、GitHub Actions上でPR差分を読み取るレビューエージェントを自作する方法を紹介する記事。ランナーにJazzを使い、モデルはOpenAI、Anthropic、OpenRouter、ローカルのOllamaから選べる構成とする。中核はモデル選択ではなく、正確性・セキュリティ・性能・テストといった観点を強制するレビュールーブリックであり、結果を構造化MarkdownでPRコメントとして投稿する。CIでは読み取り専用に制限し、リポジトリを変更させない安全設計も強調される。

## 要点

- パイプラインの基本形は、CIがリポジトリをチェックアウトし、エージェントがPR差分を読んで構造化Markdownレビューを生成し、PRコメントとして投稿する（またはログ／アーティファクトとして残す）こと
- 重要なのはモデルではなくレビュールーブリック（プロンプト／ワークフロー）であり、正確性・セキュリティ・性能・テストといった観点で実用的な構造を強制する
- GitHub Actionsではpull_requestトリガー、contents: readとpull-requests: writeの権限、actions/checkout@v4（fetch-depth: 0）、npm install -g jazz-ai、jazz --output raw workflow run code-review --auto-approveという構成を示す。APIキーはsecrets経由で渡す
- モデル／プロバイダはOpenAI、Anthropic、OpenRouter、ローカルのOllamaから選べ、環境変数を差し替えることで切り替えられるため、別のAIレビュー用サブスクリプションが不要になる
- レビュー定義はworkflows/code-review/WORKFLOW.mdに置き、生成したreview.mdをghでPRコメント投稿する。安全性のためCIではautoApproveをread-onlyに保ち、エージェントにリポジトリを変更させない

## リファレンス

- [Build your own AI code review agent in CI - DEV Community](https://dev.to/lvndry/build-your-own-ai-code-review-agent-in-ci-4mai)
- [lvndry/jazz - GitHub](https://github.com/lvndry/jazz)
- [jazzリポジトリの.github（自己適用例）](https://github.com/lvndry/jazz/tree/main/.github)

## 元情報

- https://dev.to/lvndry/build-your-own-ai-code-review-agent-in-ci-4mai
