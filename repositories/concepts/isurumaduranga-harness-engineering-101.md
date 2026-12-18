---
title: "IsuruMaduranga/harness-engineering-101 — 第一原理からエージェントを組み立てる16章の書籍リポジトリ"
url: "https://github.com/IsuruMaduranga/harness-engineering-101"
category: "概念・基礎"
category_slug: "concepts"
frame: "repositories"
kind: "repo"
tags: ["harness-engineering-101", "概念", "入門書", "エージェントループ", "コンテキスト", "ガードレール", "Stars約677"]
source: "user"
source_name: "GitHub / Isuru Wijesiri"
added_date: "2026-12-14"
space_id: 169
---

# IsuruMaduranga/harness-engineering-101 — 第一原理からエージェントを組み立てる16章の書籍リポジトリ

## 概要

「LLMは脳、ハーネスは体」を標語に、AIエージェントを第一原理から組み立てるブログシリーズを書籍化したリポジトリ（Stars約677、2026-12-14時点、Version 1.3＝2026年12月版、本文はCC BY-NC-ND 4.0、コードはMIT）。LLM APIは無状態で、毎ターン会話全体のJSON配列を送り返すだけであり、ハーネスとはその配列を構築・維持・保護するプログラムだ、という一点から出発する。全16章を通じて約300行の素のPython製トイエージェントを育てていき、各章は「失敗→最小のパッチ→その代償」の形で統一されている。著者の WSO2 の Copilot 製品開発経験が素材になっている。

## 要点

- 構成は4部: Part I The Wire（JSON配列、トークン予測、ツール、エージェントループ、キャッシュ）、Part II Running Long（コンテキスト予算、サブエージェント、実行中ループの操縦、バックグラウンド作業）、Part III The Ecosystem（フレームワークの正体、MCP・Skills・Hooks、デバッグ）、Part IV Trust, Domains, and Data（ガードレール、コーディングエージェント事例、RAG）
- 中心主張: 世間でエージェントと呼ばれるものは、あの1つのループへのパッチの集まりであり、各パッチは具体的に何かが壊れたから存在する
- 付録にモデルルーティングとコスト設計、worktreeによる分離、Plan Mode等の動作モード、再試行・レート制限・ストリーミングといった実務配管の章がある
- オンライン版（isuruwijesiri.com/harness-engineering-101）が読みやすく、リポジトリには章本文（src/*.md）と段階ごとの実行可能トイハーネス（src/harness/）が入る
- エピローグ Build Your Own で完成版トイハーネス全体に注釈が付き、読み終えた後に自分のハーネスを書く足場になる

## リファレンス

- [リポジトリ（IsuruMaduranga/harness-engineering-101）](https://github.com/IsuruMaduranga/harness-engineering-101)
- [オンライン版（書籍）](https://isuruwijesiri.com/harness-engineering-101/)

## 元情報

- https://github.com/IsuruMaduranga/harness-engineering-101
