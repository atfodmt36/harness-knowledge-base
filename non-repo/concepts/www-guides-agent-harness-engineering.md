---
title: "Agent Harness Engineering: Principles, Codex, and Research Survey"
url: "https://www.getorchestra.io/guides/agent-harness-engineering"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ガードレール", "AGENTS.md", "コンテキスト管理"]
source: "auto"
source_name: "www.getorchestra.io"
added_date: "2026-12-01"
space_id: 83
---

# Agent Harness Engineering: Principles, Codex, and Research Survey

## 概要

エージェントハーネスエンジニアリングを、モデル周辺のツール・コンテキスト・検証・制限を設計する専門領域として定義し、原則と研究動向を総覧したガイドである。Agent = Model + Harness という式を軸に、学術文献による構成要素の分解と実務側のレイヤー論を対照している。中心事例はOpenAIのCodex実験で、短いAGENTS.mdを地図として構造化ドキュメントへ誘導する設計や、他エージェントの後始末をするエージェントが、約100万行規模の開発を支えたと紹介される。2026年の3つのサーベイがハーネスをモデルとは独立した研究対象とみなす点も共通認識として示されている。

## 要点

- 定義：ハーネスエンジニアリングは、ツールアクセス、コンテキスト管理、検証ループ、ガードレール、エージェントを継続させるループなど、モデルを取り巻く仕組みを構築する専門領域であり、式では Agent = Model + Harness と表される
- 学術文献はハーネスを実行環境、ツール統合、コンテキスト管理などの構成要素に分解し、各要素の役割を OpenAI Codex の事例に対応付けて整理している。実務側の分解では可観測性とガードレールが別レイヤーとして加わる
- Codex事例：OpenAIによれば小規模な社内チームが5カ月で約100万行を出荷し、手書きはゼロ、約1,500件のプルリクエストがマージされた。成果のレバーはモデル自体ではなくハーネスだったとされる
- コンテキスト設計の工夫：約100行の AGENTS.md を目次・地図として置き、構造化された docs/ フォルダへ誘導することで、毎ターン渡す情報を絞り必要時に取得させる
- 自己清掃のループ：他のエージェントの後始末をするエージェントを配置するなど、生成だけでなく清掃・検証を担う役割分担が事例として紹介されている
- 研究動向：2026年に約5カ月の間に発表された3つの学術サーベイがいずれも、ハーネスをモデルとは別の研究対象として扱っている

## リファレンス

- [Agent Harness Engineering: Principles, Codex, and Research Survey - Orchestra](https://www.getorchestra.io/guides/agent-harness-engineering)
- [Harness engineering - OpenAI](https://openai.com/index/harness-engineering/)

## 元情報

- https://www.getorchestra.io/guides/agent-harness-engineering
