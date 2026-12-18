---
title: "OpenAI and Anthropic Will Lend You Their Harness. Should You Borrow It?"
url: "https://medium.com/@crhisto/openai-and-anthropic-will-lend-you-their-harness-should-you-borrow-it-31d9ea42cd2e"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "エージェント", "マネージドエージェント", "MCP"]
source: "auto"
source_name: "medium.com"
added_date: "2026-12-07"
space_id: 122
---

# OpenAI and Anthropic Will Lend You Their Harness. Should You Borrow It?

## 概要

モデルと、その外側で文脈構築・ツール実行・継続判断を行うハーネスを切り分け、マネージドなハーネスを借りる選択肢を比較した解説記事。OpenAI Agents API、Claude Managed Agents、AWS AgentCore、Cursor SDK／Cloud Agentsを取り上げ、それぞれ委譲できる範囲と形態の違いを整理する。一方で業務ルール・権限・予算やデータ保持要件といった責任は借り手に残るため、利便性だけでなく制御性と制約で選ぶべきだと論じる。

## 要点

- ハーネスはモデルそのものではなく、前後処理の仕組みである：文脈の組み立て、モデル呼び出し、ツール実行の振り分け、結果のフィードバック、継続・一時停止・停止の判断を担う。実行基盤であるランタイムやコード隔離用のサンドボックス、ループを自作するためのフレームワークとは区別すべきとされる
- マネージド化で借りられる部分の例：OpenAI Agents APIはCodexの基盤を公開し、文脈圧縮、ツールの発見・実行パターン、任意の並列サブエージェントを管理する。Claude Managed Agentsはエージェント定義・実行環境・セッション・イベントを分離し、ファイル操作、シェル、Webツール、MCP、キャッシュ、圧縮を含む
- AWSでは混同しやすい3層が区別される：Agents for Amazon Bedrockはマネージドなオーケストレーション、AgentCore Runtimeは自前エージェントコードのホスティング、AgentCore harnessはStrandsを基盤に設定済みのエージェントループを提供し、Gateway・Memory・Browser・Code Interpreter等と接続できる
- Cursorはソフトウェア開発特化の例で、Cursor SDKによりIDE／CLIの背後にあるコーディングエージェント用ハーネスを自前アプリケーションから利用でき、Cloud Agentsも提供される
- 借りても残る自前の責任が判断軸になる：業務ルール、権限、予算は利用者側に残る。加えてデータ要件がモデル性能より先に決め手になる場合があり、記事はClaude Managed Agentsが2026年10月時点でベータでZero Data Retention対象外である点を制約として挙げる

## リファレンス

- [OpenAI and Anthropic Will Lend You Their Harness. Should You Borrow It? (Medium)](https://medium.com/@crhisto/openai-and-anthropic-will-lend-you-their-harness-should-you-borrow-it-31d9ea42cd2e)
- [OpenAI Agents SDK ドキュメント](https://openai.github.io/openai-agents-python/)
- [Amazon Bedrock AgentCore Developer Guide](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [Anthropic ドキュメント](https://docs.anthropic.com/)
- [Cursor ドキュメント](https://docs.cursor.com/)

## 元情報

- https://medium.com/@crhisto/openai-and-anthropic-will-lend-you-their-harness-should-you-borrow-it-31d9ea42cd2e
