---
title: "AIコーディングエージェントのための Harness Engineering とは？"
url: "https://zenn.dev/yuuaan/articles/c74fcdb62a77ab"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "AGENTS.md", "ガードレール", "検証"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-04"
space_id: 103
---

# AIコーディングエージェントのための Harness Engineering とは？

## 概要

Cursor、Claude Code、CodexなどのAIコーディングエージェントがセッションを跨ぐと文脈やルールを忘れる問題に対し、プロンプトではなくリポジトリ側にルール・制約・チェック・記憶を用意するHarness Engineeringを解説する記事。HarnessをInstructions、Constraints、Feedback、Memory、Evaluationの5要素で整理し、その実践としてharness-starter-kitを作成した経緯を紹介する。AGENTS.mdやdecisions/failuresの記録、チェックスクリプト、adoption reportによって失敗を早期に検出し、判断を蓄積する狙いを示す一方、効果はまだ証明できていないと率直に述べている。

## 要点

- Harness = Instructions + Constraints + Feedback + Memory + Evaluation と定義し、プロンプト単発の制御ではなくリポジトリ自体をエージェントが作業しやすい環境にする考え方として整理している
- 具体的な配置として、ルールをAGENTS.md、判断をdocs/decisions/、失敗をdocs/failures/、チェックをscripts/check_*に残し、セッションを跨いでも参照できる永続的な記憶にする
- 効果測定としてadoption reportを残す構成を提案し、チェック／テストによるFeedbackと事後のEvaluationを分けて設計している
- harness-starter-kitは自動インストーラーではなく、対象リポジトリに合わせて最小限のharnessを追加するためのreference kitという位置づけ
- Harness Doctor的な診断で見られるのはリポジトリにdurable evidenceがあるかまでであり、エージェントが本当に良くなった証明にはならないという限界を明示している
- Djangoの小さなプロジェクトとNext.jsプロジェクトでdogfoodしながら改善中の実験段階であり、失敗を早く見つけて記憶として残す助けになる、という効能に留めている

## リファレンス

- [AIコーディングエージェントのための Harness Engineering とは？ - Zenn](https://zenn.dev/yuuaan/articles/c74fcdb62a77ab)

## 元情報

- https://zenn.dev/yuuaan/articles/c74fcdb62a77ab
