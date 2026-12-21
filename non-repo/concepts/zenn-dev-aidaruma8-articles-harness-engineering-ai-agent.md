---
title: "ハーネスエンジニアリング入門──「Agent = Model + Harness」で考えるAIエージェント開発の現実解"
url: "https://zenn.dev/aidaruma8/articles/harness-engineering-ai-agent"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ガードレール", "Lint", "CI/CD"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-21"
space_id: 216
---

# ハーネスエンジニアリング入門──「Agent = Model + Harness」で考えるAIエージェント開発の現実解

## 概要

本記事は、Birgitta Böckeler の Agent = Model + Harness という定義に基づき、モデル本体以外の周辺仕組みを設計するハーネスエンジニアリングを整理する入門解説である。Maintainability、Architecture Fitness、Behaviour という3観点で分類し、前二者は linter やフィットネス関数など既存ツールの延長で組める一方、機能の正しさを守る Behaviour は未成熟で AI生成テストと手動レビューの併用が現実解だと述べる。また OpenAI の Codex 事例で紹介される数値の出典を検証し鵜呑みにしない注意を促した上で、Maintainability から始める4ステップとハーネス自体の定期メンテナンスを提案する。

## 要点

- Agent = Model + Harness と定義し、プロンプト・コンテキスト供給・ツール・ガードレール・観測・フィードバックループなどモデル以外の周辺全体をハーネスとする。ハーネスエンジニアリングは context engineering の具体的な一形態と位置づけられる
- Fowler／Böckeler の3観点：Maintainability Harness は linter・テスト・複雑度メトリクスでコード品質を、Architecture Fitness Harness はフィットネス関数や性能テストでアーキテクチャ特性を、Behaviour Harness は機能の正しさを守る
- 最初の2観点は既存ツールの延長で構築できる一方、Behaviour Harness はプラクティスが未成熟で、AI生成テストと手動レビューのハイブリッドが現状の現実解とされる
- OpenAI の Codex 事例で流通する詳細な数値表は OpenAI 一次記事にはなく日本語の二次解説由来であるため、一般化できる根拠ではなく大規模なPRを高速に回した事例として慎重に扱うべきだと指摘する
- 導入の4ステップ：まず Maintainability を固め、次に Architecture Fitness を追加し、AGENTS.md と Behaviour を育て、最後にハーネス自身の定期メンテナンスを運用に組み込む
- 定着後は仕事の比重がコードを書くことからハーネスを育てることへ移り、その土台はテスト・規約・ログ・観測性や CI/CD といった既存の地味な仕組みの徹底である

## リファレンス

- [ハーネスエンジニアリング入門──「Agent = Model + Harness」で考えるAIエージェント開発の現実解（Zenn）](https://zenn.dev/aidaruma8/articles/harness-engineering-ai-agent)
- [Exploring Generative AI: Harness Engineering（Martin Fowler / Birgitta Böckeler）](https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html)
- [Harness Engineering（OpenAI）](https://openai.com/index/harness-engineering/)

## 元情報

- https://zenn.dev/aidaruma8/articles/harness-engineering-ai-agent
