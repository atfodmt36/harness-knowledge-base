---
title: "Add an AI Code Reviewer to Your Workflows with GitHub Actions"
url: "https://sebastien.tech/p/ai-code-review-agent-github-actions/"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["GitHub Actions", "CI/CD", "コードレビュー", "ガードレール", "AI駆動開発"]
source: "auto"
source_name: "sebastien.tech"
added_date: "2026-12-06"
space_id: 118
---

# Add an AI Code Reviewer to Your Workflows with GitHub Actions

## 概要

プルリクエストごとに実際のdiffから構造化レビューコメントを自動生成する、GitHub Actions上のAIコードレビュアーを構築するガイド。AIを人間の代替ではなく高速で一貫した初回レビュアーと位置づけ、マージ判断は人間に残す非ブロッキングな設計を徹底する。実装はプロバイダ非依存で、Mistral AIの直接APIとAmazon Bedrockの2通りを提示し、制約に応じて選べるようにしている。

## 要点

- AIレビュアーの役割は人間代替ではなく初回レビュー担当として定義する: 高速・一貫性のある基準適用・非ブロッキング（コメントのみでマージ判断は人間）・人間が高価値な判断に集中できるよう補完する
- ガードレールとして、AI単独で承認やマージ遮断をさせない。ハルシネーション、実バグの見逃し、コードコメント経由のプロンプトインジェクションのリスクを明示している
- 仕組みはPRの実際のdiffから構造化レビューコメントを1分未満で生成するGitHub Actionsワークフローで、モデル提供元に依存しない設計にする
- Mistral AI直結はAPIキー1つとcurl呼び出しで最速に始められ、無料枠とDevstral等のコーディングモデルがOSSやPoC向き。シークレット名MISTRAL_API_KEYでSettings → Secrets and variables → Actionsに保管する
- Amazon Bedrockは自社AWSアカウント内でClaude/Nova/Llama/Mistral/DeepSeek等を単一APIで使い、長期APIキーでなくIAM認証、プロンプトが学習に使われずアカウント内に留まり、モデルID変更で切替できる点が組織向き
- パターンはOpenAI互換エンドポイントにもそのまま転用でき、コードを外部に出せない場合はOllamaやvLLMで自己ホストしたモデルも使える

## リファレンス

- [Add an AI Code Reviewer to Your Workflows with GitHub Actions（原典）](https://sebastien.tech/p/ai-code-review-agent-github-actions/)
- [GitHub Actions ドキュメント](https://docs.github.com/en/actions)
- [Mistral AI ドキュメント](https://docs.mistral.ai/)
- [Amazon Bedrock ドキュメント](https://docs.aws.amazon.com/bedrock/)

## 元情報

- https://sebastien.tech/p/ai-code-review-agent-github-actions/
