---
title: "How to Guardrail an AI Agent's CI/CD Pipeline"
url: "https://tlmforge.dev/blog/guardrail-ai-agent-cicd-pipeline/"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "concept"
tags: ["ガードレール", "CI/CD", "Hooks", "コードレビュー", "単体テスト", "AI駆動開発"]
source: "auto"
source_name: "tlmforge.dev"
added_date: "2027-01-02"
space_id: 293
---

# How to Guardrail an AI Agent's CI/CD Pipeline

## 概要

PR作成やコミットが可能なAIコーディングエージェントは、クラウド認証情報やGitトークン、署名鍵などパイプラインが触れるもの全てに到達しうるため、Lintと人手レビューへの期待だけでは不十分だと論じる記事。悪い変更が物理的に通過できない機械的なゲートを、pre-commit、PR作成時、マージ前、デプロイ前の4箇所に配置することを提案する。LLMによるレビューコメントは合否を出さない意見にすぎずゲートではないこと、ローカルチェックはエージェントが制御できない場所で再実行すべきことを強調している。

## 要点

- ゲートは4箇所に置く: コミットがエージェント環境を離れる前、PR作成時、マージ前、デプロイ前。各段階が異なる失敗を止め、欠けると抜け穴になる
- 第2モデルが差分を読んで『問題なさそう』とコメントするだけではゲートではない。意見にすぎず合否判定・閾値によるスコアリング・進行の阻止がなく、機械的にパイプラインをブロックして初めてゲートになる
- プロンプト上の指示はモデルがそのターンで守る保証がないため、振る舞いのガードレールは決定的なフックでアクション自体を遮断する形が望ましい
- Stage 1のpre-commitは数秒で終わる決定的チェックに限定する: シークレットスキャン、Lint・フォーマット、変更ファイルに絞った高速な単体テストのサブセット。遅いチェックは圧力下でスキップ・迂回されやすい
- GitleaksとTruffleHogの使い分け: Gitleaksは100超の既知シークレット形式に高速に照合できpre-commit向き、TruffleHogは検出した認証情報の発行元サービスへ実際に問い合わせて有効か検証するため、より遅いCI段階向き
- 安全性に関わるチェックは、エージェントが実行経路を制御できない後段の3段階でも必ず再実行する。ローカルでの合格だけを信頼しない

## リファレンス

- [How to Guardrail an AI Agent's CI/CD Pipeline | TLM Forge Blog](https://tlmforge.dev/blog/guardrail-ai-agent-cicd-pipeline/)
- [Gitleaks - GitHub](https://github.com/gitleaks/gitleaks)
- [TruffleHog - GitHub](https://github.com/trufflesecurity/trufflehog)

## 元情報

- https://tlmforge.dev/blog/guardrail-ai-agent-cicd-pipeline/
