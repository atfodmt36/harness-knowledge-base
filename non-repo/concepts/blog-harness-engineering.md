---
title: "Harness Engineering: Beyond Prompt and Context Engineering"
url: "https://blog.niradler.com/harness-engineering"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ループエンジニアリング", "ガードレール", "Hooks"]
source: "auto"
source_name: "blog.niradler.com"
added_date: "2026-12-03"
space_id: 96
---

# Harness Engineering: Beyond Prompt and Context Engineering

## 概要

モデルを固定し、その外側の実行環境だけを変えることでエージェントの性能・コスト・安全性が大きく変わるという、ハーネスエンジニアリングの概念を整理した解説記事である。ハーネスをプロンプトやコンテキストよりも広い層として定義し、フレームワークや評価ハーネスとの違いを切り分けている。ベンチマーク事例を挙げ、改善の主戦場がモデルの重みからループ、ツール、隔離、検証といった周辺設計へ移っていると論じる。

## 要点

- エージェントはモデルとハーネスの合計であり、モデルがトークンを予測するのに対し、ハーネスは実行ループ、プロバイダ接続、ツール、コンテキスト圧縮、メモリ、権限、サブエージェント編成、拡張フックを含む重みの外側の実行環境全体を指す
- プロンプトエンジニアリングとコンテキストエンジニアリングはハーネスの内側に位置し、ハーネスエンジニアリングはそれらに加えてサンドボックス、ツール実行、リトライ規則、検証フック、状態管理までを担う
- エージェンティックフレームワークはLangChain等のインポートするライブラリ、ハーネスはCodexやClaude Code等の内部で働くランタイム、評価ハーネスはSWE-benchのようにエージェントを採点するために包むものとして区別される
- 同じモデルでもハーネスを変えるとコストと所要時間が2〜4倍変動し得る。事例としてハーネスのみの編集でGPT-5.4のTerminal-Bench 2が69.7%から77.0%へ向上し、Harness2でGLM-5がベンチマークで最大11.5ポイント、11.8ポイント向上したとされる
- モデルが基礎能力の水準を超えた後は、信頼性・コスト・安全性の大きな改善はプロンプトの言い回しよりもループ、ツール、隔離、検証から得られるというのが主張の核心である
- ハーネスエンジニアリングは重みを固定したままランタイムを変更するため、クローズドAPIモデルでも数分で改善を出荷でき、git revertで巻き戻せる利点がある

## リファレンス

- [Harness Engineering: Beyond Prompt and Context Engineering](https://blog.niradler.com/harness-engineering)

## 元情報

- https://blog.niradler.com/harness-engineering
