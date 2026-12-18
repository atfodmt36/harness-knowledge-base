---
title: "Harness Engineering Guide: How to Build an AI Agent Harness"
url: "https://www.nxcode.io/resources/news/harness-engineering-complete-guide-ai-agent-codex-2026"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "ガードレール", "ループエンジニアリング", "AGENTS.md"]
source: "auto"
source_name: "www.nxcode.io"
added_date: "2026-12-13"
space_id: 159
---

# Harness Engineering Guide: How to Build an AI Agent Harness

## 概要

AIハーネスをモデル以外の指示・ツール・自動強制されるルール・フィードバックループの総体と定義し、ハーネスエンジニアリングをその仕組みを構築する実践として解説するガイド。OpenAI、Anthropic、Stripe、LangChainなどの原典を再確認した上で、各チームが実際に何を作ったかを整理し、自分のハーネスを段階的に構築する方法を提示する。特にコンテキストエンジニアリングや検証ループを中核に、エンジニアの役割がコード執筆から環境設計と意図の明示へ移ることを示している。

## 要点

- ハーネスはモデル以外の全てと定義される。エージェントが読む指示、呼び出せるツール、自動で強制されるルール、ミスを検出・修正するフィードバックループが構成要素で、ハーネスエンジニアリングは人間がコードを書かずに信頼できる成果を得るためのその仕組みづくりである
- 実働するハーネスの仕事は、AGENTS.mdや仕様で何をすべきか伝えるInform、権限などでできることを制約するConstrain、検証で誤りを捕まえるVerifyなどに整理される
- 3本柱の1つであるコンテキストエンジニアリングでは、静的コンテキストとして短いAGENTS.mdを百科事典ではなく地図として使うこと、動的コンテキストとしてエージェントが照会できるログ・メトリクス・トレースを用意することが挙げられる。OpenAIはgit worktreeごとに使い捨ての可観測性スタックを与えている
- OpenAIの事例では、2025年8月下旬の空リポジトリから約5カ月で約100万行、手書きコードゼロ、3人（後に7人）で約1,500 PRをマージし、1人あたり1日約3.5 PR、手作業の約1/10の時間で構築したとされる。エンジニアの仕事は環境設計・意図の仕様化・フィードバックループ構築へ移った
- Anthropicの事例では、初期化エージェントが土台を作りコーディングエージェントが多数のコンテキストウィンドウにわたり漸進的に進める構成や、planner・generator・Playwright駆動のevaluatorを分ける構成が紹介される。レトロゲームメーカーでは単独実行が20分・9ドルに対し、フルハーネスは6時間・200ドルで遥かに完全なアプリを作ったというコスト対効果の現実も示される

## リファレンス

- [Harness Engineering Guide: How to Build an AI Agent Harness | NxCode](https://www.nxcode.io/resources/news/harness-engineering-complete-guide-ai-agent-codex-2026)
- [OpenAI: Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Anthropic: Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)

## 元情報

- https://www.nxcode.io/resources/news/harness-engineering-complete-guide-ai-agent-codex-2026
