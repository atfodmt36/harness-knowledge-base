---
title: "What Is an Agent Harness? Harness Engineering Explained | AcruxCore"
url: "https://acruxcore.com/blog/agent-harness"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ループエンジニアリング", "ガードレール"]
source: "auto"
source_name: "acruxcore.com"
added_date: "2026-12-20"
space_id: 209
---

# What Is an Agent Harness? Harness Engineering Explained | AcruxCore

## 概要

エージェントをモデル単体ではなく、モデルを呼び出すループ、ツール、文脈、状態、権限、検証を含む周辺コード全体として捉える概念を解説する記事。Anthropic、OpenAI、LangChain、METRや複数の研究論文の公開知見を横断し、ハーネスの構成要素と各社の定義を整理している。特に自己検証の仕組みが成果を左右しやすい一方で、ハーネスはモデル自体の能力を置き換えるものではないと注意を促す。失敗を読んでハーネスを意図的に改善するハーネスエンジニアリングの考え方を示す。

## 要点

- エージェントハーネスはモデル以外の全てであり、モデルを呼ぶループ、利用可能なツール、各回に与える文脈、記憶・状態、触れてよい対象への権限、自己検証の方法を含む
- 中核のエージェントループは、指示・ツール定義・ユーザー入力からプロンプトを組み立て、モデルの応答かツール呼び出しを受けてツール実行結果を追記し再呼び出しする反復で、ユーザー向けメッセージで終了する
- Guoらのサーベイではハーネスの実行時責務を観測、文脈、制御、行動、状態、検証の6つに分け、各種エンジニアリング報告も概ね同じ構成要素を指している
- ハーネスエンジニアリングとは、モデルやプロンプトだけを変えるのではなく、この周辺コードを意図的に設計し、失敗を読んで改善していく営みである
- 公開報告で最も頻繁に重要とされるのは検証であり、エージェントが自分の作業を信頼できる方法で確認できる仕組みを与えることが成果を左右する
- 注意点として平均的にはモデル自体の影響が依然大きく、良いハーネスはモデルを引き上げるが弱いモデルを強いモデルに変えるわけではない

## リファレンス

- [What Is an Agent Harness? Harness Engineering Explained | AcruxCore](https://acruxcore.com/blog/agent-harness)
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- [OpenAI: Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)

## 元情報

- https://acruxcore.com/blog/agent-harness
