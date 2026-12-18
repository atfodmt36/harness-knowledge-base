---
title: "What Harness Engineering Means (OpenAI, Anthropic), Explained · Aliteq"
url: "https://aliteq.com/harness-engineering-explained"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "ループエンジニアリング", "ガードレール", "自己改善ループ"]
source: "auto"
source_name: "aliteq.com"
added_date: "2026-12-13"
space_id: 158
---

# What Harness Engineering Means (OpenAI, Anthropic), Explained · Aliteq

## 概要

ハーネスエンジニアリングを、モデル自体ではなく、その周囲のループ・ツール・権限ルール・コンテキスト・評価を設計する仕事として解説する記事。モデルが次の一手を決め、人間が工学的に作るのはハーネスだという整理を軸に、OpenAIとAnthropicの一次資料とHashimotoの実践を時系列で並べる。特にAnthropicのプランナー／ジェネレータ／エバリュエータによる長時間実行の事例を通じ、コストをかけても検証まで含める設計の意味を示す。著者自身は大規模な構築経験者ではないと明示し、一次資料の読解と比較に徹している。

## 要点

- 定義：ハーネスはツール（手）、コンテキスト（短期記憶）、権限（上司に相当する制約）、評価（成績表）に喩えられ、モデル自身ではなくその周辺を設計対象とする
- 用語の出所への注意：OpenAIが造語したという二次情報は一次資料で確認できず、著者は断定を避ける。日付上はHashimotoが先に習慣を言語化し、OpenAIの2026年2月11日の記事が分野名として広めたと整理する
- Anthropicはエージェントハーネスと評価ハーネスを区別し、Claude Agent SDKを長時間動くエージェント向けハーネスの基盤として位置づける
- Anthropicの2026年3月24日の事例はプランナー／ジェネレータ／エバリュエータの3エージェント構成で、単独実行の20分・9ドルに対し6時間・200ドルをかけ、動くアプリを実際に操作して検証する設計を示す
- ハーネスの各構成要素は『モデル単独ではできないこと』への仮定を符号化しているため、モデルが進化すればその仮定自体を見直す必要がある
- Hashimoto流の実践はフレームワークではなく習慣であり、エージェントが失敗するたびに二度と同じ失敗をしないよう仕組み側を直す

## リファレンス

- [What Harness Engineering Means (OpenAI, Anthropic), Explained · Aliteq](https://aliteq.com/harness-engineering-explained)
- [OpenAI: Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Anthropic: Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)

## 元情報

- https://aliteq.com/harness-engineering-explained
