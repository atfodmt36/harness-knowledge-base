---
title: "langchain-ai/deepagents — LangChain公式の「電池同梱」エージェントハーネス（Deep Agents）"
url: "https://github.com/langchain-ai/deepagents"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["エージェントハーネス", "LangChain", "LangGraph", "サブエージェント", "スキル", "永続メモリ", "Stars約3.2万"]
source: "auto"
source_name: "GitHub / LangChain"
added_date: "2027-01-02"
space_id: 296
---

# langchain-ai/deepagents — LangChain公式の「電池同梱」エージェントハーネス（Deep Agents）

## 概要

LangChain公式のオープンソースなエージェントハーネス「Deep Agents」（Stars約3.2万、Forks約4,600、2027-01-02時点、MIT、Python／TypeScript版あり）。「batteries-included（電池同梱）」を掲げ、長時間・多段タスク向けの既定値を備えた意見のある（opinionated）ハーネスとして、サブエージェントへの委譲（独立したコンテキストウィンドウ）、プラガブルなファイルシステム、コンテキスト要約とツール出力のディスク退避、シェル実行、永続メモリ、ツール呼び出しへの人間の承認・編集・却下（human-in-the-loop）、オンデマンドで読み込むSkills、MCP連携を一式同梱する。基盤はLangGraphで、ストリーミング・永続化・チェックポイントとLangSmithによるトレース・評価・デプロイに対応する。READMEは階層を明示し、フルハーネスが欲しければDeep Agents、軽いハーネスならLangChainのcreate_agent、ループ自体の形が合わなければLangGraphへ降りる、という使い分けを示す。Claude Codeに着想を得て「何が汎用性を生むか」を特定し押し広げる試みだと位置付けている。

## 要点

- ハーネスの部品一式を同梱：サブエージェント、ファイルシステム、コンテキスト管理（要約＋退避）、シェル、永続メモリ、human-in-the-loop、Skills、MCP。部品は拡張・上書き・差し替え可能でフォーク不要
- モデル非依存：ツール呼び出し対応のLLMならフロンティア／オープンウェイト／ローカル（Ollama、vLLM等）まで利用可能
- 階層の明示：Deep Agents（フルハーネス）／create_agent（最小ハーネス）／LangGraph（グラフ実行基盤）と、必要な抽象度で選べる。LangGraphのグラフ自体をサブエージェントとして差し込むこともできる
- セキュリティモデルは「LLMを信頼する」前提で、境界はモデルの自己抑制ではなくツール／サンドボックス側で強制すべきだと明記。ターミナル用コーディングエージェント版Deep Agents Codeも提供

## リファレンス

- [リポジトリ（langchain-ai/deepagents）](https://github.com/langchain-ai/deepagents)
- [公式ドキュメント（Deep Agents overview）](https://docs.langchain.com/oss/python/deepagents/overview)

## 元情報

- https://github.com/langchain-ai/deepagents
