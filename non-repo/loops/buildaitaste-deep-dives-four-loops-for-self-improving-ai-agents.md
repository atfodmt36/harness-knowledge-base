---
title: "Four Loops for Self-Improving AI Agents"
url: "https://buildaitaste.com/deep-dives/four-loops-for-self-improving-ai-agents"
category: "ループ・自律実行"
category_slug: "loops"
frame: "non-repo"
kind: "concept"
tags: ["ループエンジニアリング", "自己改善ループ", "ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "検証"]
source: "auto"
source_name: "buildaitaste.com"
added_date: "2026-12-30"
space_id: 272
---

# Four Loops for Self-Improving AI Agents

## 概要

エージェントの失敗を層ごとに処理するため、4つの入れ子になったフィードバックループでハーネスを構成するループエンジニアリングを解説する記事。内側から、タスク中の自己修正、自動採点による品質ゲート、外部イベントによる起動、本番トレースに基づく継続的改善が積み重なる。特に最外層のL4がプロンプトやツール、設定を更新して内側の全ループに作用することで、システムが単に反復するのではなく改善を蓄積すると説明される。

## 要点

- L1 Agent Loop：LLMがツールを呼び、結果を観測して再考する反復でタスク完了まで進み、実行途中の自己修正を担う
- L2 Verification Loop：Graderがルーブリックに対して出力を評価し、合格なら納品、不合格なら構造化されたフィードバックを返してL1を再試行させる自動品質ゲート
- L3 Event-Driven Loop：Slack、webhook、cronなどの外部イベントでエージェントを起動し、人間が依頼を中継しなくても実行が始まる仕組み
- L4 Hill Climbing Loop：本番トレースを定期的に集めてパターンを検出し、プロンプト・ツール・設定にパッチを当てる。内側のL1〜L3自体を更新する点が、単なる繰り返しでなく改善の複利化につながる
- 構造は4層の入れ子で、各層が内側を包み失敗モードを適切な層で処理する。記事には各ループの疑似コード、具体シナリオ、判断用チェックリストと比較が含まれる
- このパターンは仕様ではなくRFCも存在しないと明記され、Swyxが2026年6月のAI Engineer World's Fair基調講演で広めたものとされる

## リファレンス

- [Four Loops for Self-Improving AI Agents — Build Your AI Taste](https://buildaitaste.com/deep-dives/four-loops-for-self-improving-ai-agents)

## 元情報

- https://buildaitaste.com/deep-dives/four-loops-for-self-improving-ai-agents
