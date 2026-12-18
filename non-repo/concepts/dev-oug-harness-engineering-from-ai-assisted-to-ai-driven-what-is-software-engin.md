---
title: "Harness Engineering: From AI-Assisted to AI-Driven, What Is Software Engineering Undergoing?"
url: "https://dev.to/oug/harness-engineering-from-ai-assisted-to-ai-driven-what-is-software-engineering-undergoing-l6n"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ループエンジニアリング", "自己改善ループ", "ガードレール"]
source: "auto"
source_name: "dev.to"
added_date: "2026-11-28"
space_id: 66
---

# Harness Engineering: From AI-Assisted to AI-Driven, What Is Software Engineering Undergoing?

## 概要

OpenAI、Anthropic、Mitchell Hashimotoの2025〜2026年の検証ブログを基に、ハーネスエンジニアリングを解説する概念記事。AI支援からAI駆動への移行では、エンジニアはコードを書く職人から、エージェントが失敗を繰り返さない環境を設計するシステム設計者へ変わると論じる。長時間エージェント向けの文脈引き継ぎ、機能リストによる進捗管理、ブラウザ自動化による自己検証、生成と評価の分離といった具体的なハーネス設計を紹介している。

## 要点

- Hashimotoによる定義：エージェントがミスをするたびに、そのミスを二度と繰り返さない仕組みを工学的に作ることがハーネスエンジニアリング
- 中核はミスを予測することではなく、制約と駆動を両立させ、ミスが起きにくく実行・検証可能な環境を設計すること。失敗時に再試行させるのではなく、欠けている能力を環境側で補う
- OpenAIの事例：2025年8月に3人チームが手書きコード禁止で開始し、5か月で100万行規模をCodexで出荷。チームの仕事はAIを使うことではなくAIを使えるようにすることだった
- 進行的コンテキスト管理：claude-progress.txtのような構造化ファイルでセッション間の状態を引き継ぐ。Anthropicは記憶のない交代制エンジニアに例え、次セッションが即引き継げるstructured handoffを重視
- Feature Listによる完了管理：初期化エージェントが要件を200超の小機能に分割し未完了として登録、コーディングエージェントは1件ずつ処理し完了後にのみ状態を変えることで早期の完了宣言を防ぐ
- 自己検証と評価の分離：Puppeteerで自作アプリを実際に操作・スクリーンショットして確認させる。Anthropicは自己評価が甘くなる問題に対し、GAN着想のGenerator＋Evaluatorという生成と評価を分けた二重エージェントを設計

## リファレンス

- [Harness Engineering: From AI-Assisted to AI-Driven, What Is Software Engineering Undergoing? (dev.to)](https://dev.to/oug/harness-engineering-from-ai-assisted-to-ai-driven-what-is-software-engineering-undergoing-l6n)

## 元情報

- https://dev.to/oug/harness-engineering-from-ai-assisted-to-ai-driven-what-is-software-engineering-undergoing-l6n
