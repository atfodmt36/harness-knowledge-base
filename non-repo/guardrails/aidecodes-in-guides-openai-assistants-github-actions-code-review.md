---
title: "OpenAI Assistants GitHub Actions code review: Production Guide"
url: "https://aidecodes.in/guides/openai-assistants-github-actions-code-review/"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "service"
tags: ["GitHub Actions", "コードレビュー", "CI/CD", "ガードレール", "AI駆動開発", "OpenAI"]
source: "auto"
source_name: "aidecodes.in"
added_date: "2026-12-26"
space_id: 248
---

# OpenAI Assistants GitHub Actions code review: Production Guide

## 概要

GitHub Actions上でOpenAIのResponses APIを呼び出し、PR差分を自動レビューする仕組みの構築ガイド。旧Assistants APIからの移行を前提に、モデル・指示・ツール定義をリクエストごとに渡す方式や、function callingで重大度・ファイル・行・コメントの構造化出力を得る方法を説明する。ワークフロー作成、シークレットと権限設定、差分取得からレビューコメント投稿までの流れを示し、コーディング規約の自動適用を目指す。

## 要点

- ワークフローはpull_request_targetのopened/synchronizeで起動し、ubuntu-latest上でactions/checkout@v4、actions/setup-python@v5（Python 3.10）、pip install openaiを実行する構成を示す
- 小さなPythonスクリプトがPR差分を取得し、プロンプトとfunction schema付きでOpenAI Responsesエンドポイントへ送り、返されたtool callsを解析してレビューコメントとして投稿する
- 旧Assistants APIはResponses APIに置き換えられ、モデル・instructions・ツール定義をリクエストごとに渡す必要がある点が移行上の前提になる
- レビュー出力はseverity、file、line、commentを持つJSONとして構造化し、function callingで受け取ることでコメント投稿を自動化しやすくする
- シークレットとしてGITHUB_TOKENとOPENAI_API_KEYを用意し、カスタムトークン使用時はpermissionsにcontents: readとpull-requests: writeを設定する

## リファレンス

- [OpenAI Assistants GitHub Actions code review: Production Guide | AI Decodes](https://aidecodes.in/guides/openai-assistants-github-actions-code-review/)
- [OpenAI API Reference: Responses](https://platform.openai.com/docs/api-reference/responses)
- [GitHub Docs: Events that trigger workflows - pull_request_target](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

## 元情報

- https://aidecodes.in/guides/openai-assistants-github-actions-code-review/
