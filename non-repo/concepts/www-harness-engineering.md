---
title: "Harness Engineering: What an AI Agent Harness Is"
url: "https://www.systemdesign.academy/harness-engineering"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "ガードレール", "ループエンジニアリング"]
source: "auto"
source_name: "www.systemdesign.academy"
added_date: "2026-12-17"
space_id: 185
---

# Harness Engineering: What an AI Agent Harness Is

## 概要

言語モデル単体はテキストの読み書きしかできないため、それを実際に作業するエージェントにするループ、メモリ、ツール実行、停止規則といった周辺コードがハーネスであり、その設計がハーネスエンジニアリングだと解説するページである。モデルとの境界は、入力される会話と、出力されるツール要求または回答の2つに限定される。モデルが推測しハーネスが検証するという分担を前提に、苦手分野をツールで補い、ツール要求を信頼できない入力として扱い、固定タスクで変更を測定すべきだと説く。LangChain／LangGraphで評価・トレーシング・サンドボックスを含むハーネスを構築する内容や、2026年のオープンソースハーネスの比較にも触れている。

## 要点

- エージェントはモデルとハーネスの合計であり、モデルはテキストの読み書きしかできない。ハーネスは通常のコードで、ループ、会話のメモリ、ツールランナー、停止規則を担い、モデルと交差するのは入力される会話と、出力されるツール要求または回答の2つだけである
- 最小限で有用なハーネスは、1つのツール、1つのループ、ステップ数の上限から構成される
- ハーネスエンジニアリングの設計対象は、モデルを繰り返し呼ぶループ、利用可能なツールとその実行コード、各呼び出しでコンテキストに入れる内容、停止規則、安全と測定のためのガードレールと評価である
- 原則は「モデルが推測し、ハーネスが検証する」こと。モデルが苦手なことをツールで補い、すべてのツール要求を信頼できない入力として扱い、厳格なステップ上限を設ける
- ハーネスの変更は感覚ではなく、固定されたタスクセットで毎回測定して評価すべきだとされる
- 構築要素として、メモリ、トレーシング、小規模なevalハーネス、エージェント失敗時のミドルウェア、サンドボックスを備えたDeep Agentsが挙げられ、LangChainとLangGraphによる実装にも触れる

## リファレンス

- [Harness Engineering: What an AI Agent Harness Is - System Design Academy](https://www.systemdesign.academy/harness-engineering)

## 元情報

- https://www.systemdesign.academy/harness-engineering
