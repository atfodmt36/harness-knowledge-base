---
title: "How I Built a Multi-Agent Code Review Pipeline"
url: "https://dev.to/thegdsks/how-i-built-a-multi-agent-code-review-pipeline-47i"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "practice"
tags: ["コードレビュー", "GitHub Actions", "CI/CD", "ガードレール", "Lint", "AI駆動開発"]
source: "auto"
source_name: "dev.to"
added_date: "2026-12-08"
space_id: 128
---

# How I Built a Multi-Agent Code Review Pipeline

## 概要

PRレビューを単一エージェントに任せるのではなく、スタイル、ロジック、セキュリティに特化した3つのエージェントに分割する実践記録である。GitHub ActionsでPR作成・更新時に差分を取得して各エージェントを並行実行し、オーケストレーターが結果を重複排除して1つの要約コメントに集約する。これにより指摘のノイズを減らしつつ、観点ごとの専門性を保つ設計と、却下された指摘に基づく定期的なプロンプト改善が示されている。

## 要点

- 単一エージェントにスタイル・ロジック・セキュリティを同時に担わせる方式の問題に対し、人間のチームと同様に責務を分割するのが解決策だとする
- Agent 1はスタイルチェッカーとして書式・命名・Lintを、Agent 2は差分とコンテキストファイルを読んでバグやエッジケースの欠落を、Agent 3はOWASP Top 10に基づきSQLインジェクション・XSS・ハードコードされた秘密情報などを担う
- 各エージェントには狭い役割と、指摘すべきもの・無視すべきものの具体的なルールや反例を与え、大きな単一プロンプトにしない
- オーケストレーターが3エージェントをPromise.allで並行実行し、結果を重複排除してPRへ要約コメントを1つだけ投稿することで、3つのボットによるノイズを避ける
- GitHub Actionsでpull_requestのopened/synchronizeをトリガーに差分を取得し、node scripts/run-review.jsに差分とPR番号を渡して実行する構成を示す
- 却下された指摘をもとに2週間ごとにプロンプトを調整し、誤検知を減らす運用を推奨する

## リファレンス

- [How I Built a Multi-Agent Code Review Pipeline - DEV Community](https://dev.to/thegdsks/how-i-built-a-multi-agent-code-review-pipeline-47i)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)

## 元情報

- https://dev.to/thegdsks/how-i-built-a-multi-agent-code-review-pipeline-47i
