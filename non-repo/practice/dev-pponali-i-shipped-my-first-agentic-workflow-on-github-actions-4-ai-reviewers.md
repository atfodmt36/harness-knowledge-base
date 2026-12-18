---
title: "I shipped my first agentic workflow on GitHub Actions — 4 AI reviewers on every PR"
url: "https://dev.to/pponali/i-shipped-my-first-agentic-workflow-on-github-actions-4-ai-reviewers-on-every-pr-321b"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["GitHub Actions", "CI/CD", "コードレビュー", "ガードレール", "AI駆動開発", "ハーネス"]
source: "auto"
source_name: "dev.to"
added_date: "2026-12-07"
space_id: 124
---

# I shipped my first agentic workflow on GitHub Actions — 4 AI reviewers on every PR

## 概要

1人で農業支援アプリKhetisahayakを開発する著者が、自分以外にレビュアーがいない問題を解消するため、GitHub Actions上に4人のAIレビュアーとテスト実行を組み込んだ実践記録である。全体はワークフローのYAMLと約120行のPythonスクリプトの2ファイルだけで構成され、追加インフラなしにPRごとに約5〜10分でレビューコメント4件とテスト報告1件を返す。並列実行と逐次チェーンを組み合わせたDAGでレビューを編成し、最後のゲートジョブが全結果を集約する。

## 要点

- 構成は2ファイルのみ：.github/workflows/code-review-agents.yml が編成を担い、約120行の .github/scripts/review_agent.py がペルソナごとにGeminiを1回呼ぶ。Lambdaやキュー、専用レビューサービスなしでGitHub Actionsをランタイムにする
- トリガーは pull_request の opened／synchronize／reopened で、対象ブランチは main と develop。PRごとに約5〜10分でAIコメント4件とテスト報告1件が付く
- 5ジョブのDAG設計：peer-review、security-review、test-execution は並列開始し、lead-review は peer-review の後、architect-review は lead-review の後に逐次実行する。review-gate は if: always() で全ジョブを needs に集約する最終ゲート
- 観点の分担：peer はコードスタイル・正確性・DRY、security は OWASP・シークレット・インジェクション・認証を担当し、ペルソナは Senior Developer、CSO、Engineering Lead、Software Architect の4役
- 各レビュージョブは共通の4ステップ（checkout、gh pr diff で差分取得、Pythonスクリプト実行、gh pr comment で投稿）に揃えられ、テンプレートとして複製しやすい
- test-execution は Jest と Flutter のテストを実Postgresコンテナで実行する。AIレビューだけでなく実テストも同じゲートに含める点と、Gemini APIのレート制限時のフォールバックが示される点が運用上の示唆になる

## リファレンス

- [原典：I shipped my first agentic workflow on GitHub Actions — 4 AI reviewers on every PR](https://dev.to/pponali/i-shipped-my-first-agentic-workflow-on-github-actions-4-ai-reviewers-on-every-pr-321b)
- [GitHub Actions ドキュメント](https://docs.github.com/en/actions)
- [Gemini API ドキュメント](https://ai.google.dev/gemini-api/docs)

## 元情報

- https://dev.to/pponali/i-shipped-my-first-agentic-workflow-on-github-actions-4-ai-reviewers-on-every-pr-321b
