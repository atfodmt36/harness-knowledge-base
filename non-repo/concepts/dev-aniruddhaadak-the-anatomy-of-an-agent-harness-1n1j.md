---
title: "The Anatomy of an Agent Harness"
url: "https://dev.to/aniruddhaadak/the-anatomy-of-an-agent-harness-1n1j"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "コンテキストエンジニアリング", "ガードレール", "ループエンジニアリング"]
source: "auto"
source_name: "dev.to"
added_date: "2026-11-28"
space_id: 64
---

# The Anatomy of an Agent Harness

## 概要

ステートレスなLLMを自律的なエージェントに変える基盤「エージェントハーネス」を、Anthropic、OpenAI、Perplexity、LangChainの取り組みを横断して解剖する解説記事。ハーネスをモデル以外の全インフラと定義し、プロンプト／コンテキスト／ハーネスの3層の工学として位置づける。本番ハーネスの12構成要素としてオーケストレーションループ、ツール、メモリ、コンテキスト管理などを具体例とともに整理している。

## 要点

- ハーネスはLLMを包むソフトウェア基盤全体を指す：オーケストレーションループ、ツール、メモリ、コンテキスト管理、状態永続化、エラー処理、ガードレールを含む。AnthropicはClaude Code SDKを、OpenAI Codexチームはモデル以外の基盤をハーネスと位置づける
- LangChainの定式『モデルでなければハーネスである』が示す通り、エージェントの振る舞いの差はモデル自体ではなく周辺の仕組みで生まれるという視点が提示される
- 工学の3層は同心円状に整理される：プロンプトエンジニアリング（指示の作成）、コンテキストエンジニアリング（何をいつ見せるか）、ハーネスエンジニアリング（前二者に加えツール編成・状態永続化・エラー回復・検証ループ・安全強制・ライフサイクル管理）
- 本番ハーネスは12の構成要素からなるとし、冒頭で詳述されるのはループ、ツール、メモリ、コンテキスト管理。ツール例としてClaude Codeのファイル操作・検索・実行・Web・コードインテリジェンス・サブエージェント生成の6分類、OpenAI Agents SDKのfunction tools・hosted tools・MCPサーバーツールが挙がる
- メモリはセッションを跨ぐ長期記憶が鍵で、CLAUDE.md／自動生成MEMORY.md、LangGraphの名前空間JSON Store、OpenAI SessionsのSQLite／Redisが対比される。Claude Codeは1件約150文字の軽量索引（常時読込）、必要時に読む詳細トピック、検索時のみ参照する生トランスクリプトの3層で構成する
- コンテキスト管理の目標は望ましい結果の確率を最大化する最小の高信号トークン集合を見つけること。Codexではサーバー制御のシステムメッセージ、ツール定義、開発者指示、ユーザー指示、会話履歴という優先順位スタックが用いられる

## リファレンス

- [The Anatomy of an Agent Harness - DEV Community](https://dev.to/aniruddhaadak/the-anatomy-of-an-agent-harness-1n1j)

## 元情報

- https://dev.to/aniruddhaadak/the-anatomy-of-an-agent-harness-1n1j
