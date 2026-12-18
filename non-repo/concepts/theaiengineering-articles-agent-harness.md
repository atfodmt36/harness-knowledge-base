---
title: "What is an agent harness? Parts, examples, and design"
url: "https://theaiengineering.com/articles/agent-harness"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Hooks", "ガードレール", "ループエンジニアリング"]
source: "auto"
source_name: "theaiengineering.com"
added_date: "2026-12-15"
space_id: 174
---

# What is an agent harness? Parts, examples, and design

## 概要

エージェントハーネスは、言語モデルの周囲でツールループを実行し、コンテキストを管理し、行動を制限することで、モデルをAIエージェントとして動作させるソフトウェアである。本記事はその動作サイクルと8つの構成要素、フレームワークやモデルとの違いを整理し、Claude Agent SDK、Codex、Strands harness、Amazon Bedrock AgentCore harnessなど実在のハーネスを比較する。あわせて、モデル周辺の設計全般を担うハーネスエンジニアリングや、自作すべき場合についても触れる解説である。

## 要点

- ハーネスの中核サイクルは、文脈の組み立て→モデル呼び出し→権限ルールによるツール呼び出しの確認の繰り返しであり、ReActの推論・行動・観察をプロンプトではなくコードで実行する。Codexでは各リクエストに指示、ツール、サンドボックス説明、作業ディレクトリ、最大32 KiBまでマージされたAGENTS.mdが含まれる
- 多くのハーネスに共通する8部品は、ツールループ、ツール定義と実行、コンテキスト管理とコンパクション、権限と承認、サンドボックス、hooks、メモリとセッション状態、評価と可観測性である
- 権限設計の例として、Claude Agent SDKはhooks、denyルール、askルール、権限モード、allowルール、承認コールバックの順に確認し、Codexは承認ポリシーとサンドボックスモードを組み合わせる
- サンドボックスは内部で実行されるものしか守らない。OpenAIの2026年1月の解説では、CodexはMCPサーバー由来のツールをサンドボックス化していなかったとされる
- 2026年6月の論文“What makes a harness a harness”はハーネスの形式的条件を提案し、Claude Code、Codex CLI、OpenHandsを含む6つのコーディングエージェントで検証し、フレームワーク、SDK、IDEプラグイン、オーケストレーター、評価ハーネスと区別する
- ハーネスエンジニアリングは、モデルの周囲にある指示、ツール、環境、フィードバックループ、チェックを設計し、エージェントを成功させる仕事と位置づけられる

## リファレンス

- [What is an agent harness? Parts, examples, and design](https://theaiengineering.com/articles/agent-harness)

## 元情報

- https://theaiengineering.com/articles/agent-harness
