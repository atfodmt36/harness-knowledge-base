---
title: "The Anatomy of an Agent Harness"
url: "https://ai-workflow-library-beta.vercel.app/en/workflows/the-anatomy-of-an-agent-harness/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ガードレール", "ループエンジニアリング"]
source: "auto"
source_name: "ai-workflow-library-beta.vercel.app"
added_date: "2026-12-16"
space_id: 180
---

# The Anatomy of an Agent Harness

## 概要

エージェントハーネスを、LLM単体ではなくそれを自律的に動作させる完全なソフトウェア基盤として定義し、Anthropic、OpenAI、Perplexity、LangChainの取り組みを横断して解説する記事。プロンプト、コンテキスト、ハーネスの3層の関係を整理した上で、本番ハーネスを構成する12の要素を提示する。特にオーケストレーションループ、ツール、メモリ、コンテキスト管理について、各製品の具体的な実装方式を対比しながら、状態を持たないモデルを有能なエージェントへ変える仕組みを明らかにしている。

## 要点

- ハーネスはステートレスなLLMを包む完全なソフトウェア基盤であり、オーケストレーションループ、ツール、メモリ、コンテキスト管理、状態永続化、エラー処理、ガードレールを含む
- 工学は3層に整理される：プロンプトエンジニアリング、コンテキストエンジニアリング、そして両者を包含しツール統制・状態永続化・エラー回復・検証ループ・安全性強制・ライフサイクル管理まで担うハーネスエンジニアリング
- オーケストレーションループの基本動作は、プロンプト組み立て→LLM呼び出し→出力解析→ツール呼び出し実行→結果のフィードバックを完了まで繰り返すこと
- ツールの実装例として、Claude Codeはファイル操作・検索・実行・Webアクセス・コードインテリジェンス・サブエージェント生成の6カテゴリを提供し、OpenAI Agents SDKはfunction tools、hosted tools、MCPサーバーツールに対応する
- 長期メモリは製品ごとに異なり、AnthropicはCLAUDE.mdと自動生成されるMEMORY.md、LangGraphは名前空間で整理されたJSON Store、OpenAIはSQLiteやRedisを-backedとするSessionsを用いる。Claude Codeは1件約150文字の軽量インデックスを常時読み込み、詳細なトピックファイルは必要時、原文トランスクリプトは検索時のみ参照する3層構造を取る
- コンテキスト管理ではAnthropicが望ましい結果の可能性を最大化する最小の高シグナルトークン集合を目指し、OpenAI Codexはサーバー管理のシステムメッセージを最優先とし、ツール定義、開発者指示、カスケードするAGENTS.md（32 KiB上限）等のユーザー指示、会話履歴の順に優先度スタックを適用する

## リファレンス

- [The Anatomy of an Agent Harness | AI Workflow Library](https://ai-workflow-library-beta.vercel.app/en/workflows/the-anatomy-of-an-agent-harness/)

## 元情報

- https://ai-workflow-library-beta.vercel.app/en/workflows/the-anatomy-of-an-agent-harness/
