---
title: "仕様駆動開発でAIエージェントを構築する第一歩 | AI Tech Notes"
url: "https://aitechnotes.com/articles/187.html"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["仕様駆動開発", "AI駆動開発", "テスト駆動開発", "AIエージェント", "JSON Schema", "検証"]
source: "auto"
source_name: "aitechnotes.com"
added_date: "2026-12-27"
space_id: 254
---

# 仕様駆動開発でAIエージェントを構築する第一歩 | AI Tech Notes

## 概要

仕様駆動開発（SDD）をAIエージェント開発に導入するための入門記事。LLMの確率的で予測困難な振る舞いに対し、機械可読な形式的仕様を先に定義することで予測可能性と保守性を高める考え方を、テスト駆動開発との違いとともに解説する。具体策として、ツール入出力のJSON Schema、意思決定ルールのYAML、pydanticとpytestによる仕様準拠テストという3ステップと、仕様作成から反復改善までのワークフローを示す。

## 要点

- SDDは形式的仕様を先に機械可読な形で定義し、『システムが何をすべきか』に基づいて実装・検証・AIの挙動制御を行う手法で、動作検証に焦点を当てるTDDとは役割が異なる
- LLMを使うAIエージェントは振る舞いが確率的で予測困難なため、仕様を先行させることで予測可能性と保守性の高い自動化システムを目指す
- 実装の3ステップは、JSON Schemaでツール入出力を定義すること、YAMLでエージェントの意思決定ルールを明記すること、仕様ベースのテストで準拠を検証すること
- 仕様準拠の検証例としてPythonのpydanticとpytestが挙げられており、仕様をテストで確かめる構成が示される
- ワークフローは仕様ドラフト作成、実装と仕様コードの統合、テストと反復改善のフェーズで進め、SDDとTDDは『仕様をテストで検証する』相補的な組み合わせと位置づけられる

## リファレンス

- [仕様駆動開発でAIエージェントを構築する第一歩 | AI Tech Notes](https://aitechnotes.com/articles/187.html)

## 元情報

- https://aitechnotes.com/articles/187.html
