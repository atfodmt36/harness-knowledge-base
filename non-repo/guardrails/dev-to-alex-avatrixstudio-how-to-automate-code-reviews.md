---
title: "How to Automate Code Reviews with AI GitHub Actions"
url: "https://dev.to/alex_avatrixstudio/how-to-automate-code-reviews-with-ai-github-actions-5dc3"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "practice"
tags: ["コードレビュー", "GitHub Actions", "CI/CD", "AI駆動開発", "ガードレール"]
source: "auto"
source_name: "dev.to"
added_date: "2026-12-29"
space_id: 265
---

# How to Automate Code Reviews with AI GitHub Actions

## 概要

PR作成をトリガーに差分をAIモデルへ送り、提案・バグ・改善点をPRコメントとして返すGitHub Actionsワークフローを、約15分で構築する手順を解説する実践記事。ワークフローファイルの作成、Anthropic APIキーのSecrets登録、github-scriptによるコメント投稿が中核で、プロバイダは差し替え可能とされる。変更ファイルへの絞り込みやCODING_STANDARDS.mdのプロンプト投入、構造化フィードバックといった改善策、コスト目安、人間レビューを置き換えない限界も示している。

## 要点

- pull_requestをトリガーに.github/workflows/ai-review.ymlを実行し、git diff origin/${base_ref}...HEADで差分をdiff.txtに抽出してAIモデルへ送り、actions/github-script@v7のissues.createCommentでレビューコメントをPRに投稿する
- APIキーはSettings > Secrets and variables > ActionsにANTHROPIC_API_KEYとして登録する。記事ではAnthropic Claudeを例にするが、他のAIプロバイダへの差し替えも可能とされる
- 改善策として、変更された重要ファイルだけに絞るフィルタ、CODING_STANDARDS.mdを読み込んでプロンプトに含めチーム規約に沿ってレビューさせる方法、大規模PRは手動レビューにする運用が挙げられる
- 自由形式ではなく構造化データが欲しい場合は、差分を構造化データAPIに通して構造化フィードバックを得る方法にも触れている
- コスト目安としてClaude Sonnetは入力1Kトークンあたり約0.003ドル、典型的なPR差分500〜2000トークンで1レビュー約0.006ドルと試算している
- AIレビューが得意なのは未使用変数、エラー処理漏れ、セキュリティのアンチパターン、スタイル違反などのパターン検出であり、ビジネスロジックやアーキテクチャの問題は検出できないため人間のレビューは残すべきとしている

## リファレンス

- [How to Automate Code Reviews with AI GitHub Actions - DEV Community](https://dev.to/alex_avatrixstudio/how-to-automate-code-reviews-with-ai-github-actions-5dc3)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [actions/github-script](https://github.com/actions/github-script)

## 元情報

- https://dev.to/alex_avatrixstudio/how-to-automate-code-reviews-with-ai-github-actions-5dc3
