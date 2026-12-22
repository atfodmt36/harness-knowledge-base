---
title: "Agent Harness Engineering: The Emerging Discipline of Building Runtime Scaffolding Around LLM Agents"
url: "https://github.com/balakreshnan/samples2026/blob/HEAD/ProServIndustry/agent-harness-engineering-report.md"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ガードレール", "ループエンジニアリング", "MCP"]
source: "auto"
source_name: "github.com"
added_date: "2026-12-22"
space_id: 220
---

# Agent Harness Engineering: The Emerging Discipline of Building Runtime Scaffolding Around LLM Agents

## 概要

LLMエージェントのハーネスエンジニアリングを、新興の工学分野として定義・分類したレポートである。ハーネスを、ツール実行、コンテキスト管理、実行ループ、権限・サンドボックス、メモリ、可観測性・評価を担うランタイム制御層と位置づけ、実行前の組み立てであるスキャフォールディングと区別する。主要フレームワークをグラフ型、クルー型、会話型マルチエージェント、軽量単一ループ型などに整理し、MCPがツール相互運用の事実上の標準になりつつあるとする。一方で、本番成熟度の評価にはベンダーバイアスや歴史の浅さによる限界があることも明記している。

## 要点

- ハーネスはLLMと実行環境の間にあるランタイム制御層で、ツール登録・ディスパッチ、コンテキストウィンドウ管理、実行ループ、権限付与・サンドボックス、メモリ、可観測性・評価を担い、確率的なモデルを長時間タスクでも信頼性・安全性・監査可能性のある動作へ寄せる
- スキャフォールディングとハーネスの区別：前者は実行前にシステムプロンプト編成・ツール登録・サブエージェント定義を行う組み立て作業（エージェントが何であるか）、後者はツール実行・コンテキスト管理・安全策の強制・セッション永続化などの実行時統制（どう制御されるか）
- アーキテクチャは複数系統に収束している：グラフ型状態機械（LangGraph、Google ADK）、ロール型クルー（CrewAI）、イベント駆動の会話型マルチエージェント（AutoGen／MS Agent Framework）、軽量な単一ループ＋ハンドオフ（OpenAI Agents SDK、Claude Agent SDK、Smolagents）、メモリ優先や評価優先（Inspect AI、pydantic_evals）のハーネス
- 主要モデル提供者（OpenAI、Anthropic、Google、Microsoft）がいずれもオープンソースのハーネスを提供しベンダーロックインが緩みつつあり、ツール相互運用の事実上の標準としてMCP（Model Context Protocol）が位置づけられる
- 信頼度に関する自己評価：定義・フレームワーク目録・アーキテクチャ分類は高信頼だが、本番成熟度の相対評価はベンダーバイアスと歴史の浅さのため中程度、価格やスター数など変動の速い数値は低信頼として扱うべきとされる
- レポートは公開文献を統合した5層のリファレンスアーキテクチャを提示し、ハーネスエンジニアリングをそのランタイム層を設計・運用・評価する専門分野として定義する

## リファレンス

- [Agent Harness Engineering report (balakreshnan/Samples2026)](https://github.com/balakreshnan/Samples2026/blob/HEAD/ProServIndustry/agent-harness-engineering-report.md)
- [Anthropic Engineering: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## 元情報

- https://github.com/balakreshnan/samples2026/blob/HEAD/ProServIndustry/agent-harness-engineering-report.md
