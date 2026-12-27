---
title: "Claude Code の超能力エンジン：Agent Harness を深く理解する"
url: "https://qiita.com/ohe009528/items/3ffe660636a74d898646"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Hooks", "E2Eテスト", "ループエンジニアリング"]
source: "auto"
source_name: "qiita.com"
added_date: "2026-12-27"
space_id: 252
---

# Claude Code の超能力エンジン：Agent Harness を深く理解する

## 概要

Claude Codeが長時間タスクでゴールを見失い、未完了でも完了を宣言し、修正で別機能を壊すといった破綻を防ぐ仕組みとして、Agent Harnessを解説する記事である。Harnessをモデル自体ではなく、ツール・知識・検証・引き継ぎを含む実行環境の設計と定義し、その6コンポーネントと設計原則を整理する。さらにAnthropic公式の事例として、初期化と実装を分けたデュアルAgent構成と、生成と評価を分けた3 Agent構成を紹介し、自律完走のための具体策を示す。

## 要点

- Harnessはモデルを包む実行環境であり、コーディングエージェント＝AIモデル＋Harnessと定義される。プロンプトエンジニアリングではなく、使えるツール・知識の読み込みタイミング・成果物の検証方法を設計するコンテキストエンジニアリングの一部と位置づけられる
- 6大コンポーネントはCLAUDE.md（起動時注入される指示）、MCP Servers（ツール拡張）、Skills（オンデマンドの知識モジュール）、Sub-agents（コンテキスト分離したサブタスク実行）、Hooks（イベント駆動の検証・整形・通知）、Back-pressure（テスト・型チェック等による自己検証）
- 設計原則として段階的開示とコンテキストウィンドウの希少性が挙げられ、成功時は沈黙し失敗時だけエラーを返すことで、大量の成功ログでコンテキストを埋めないようにする
- Anthropicのフェーズ1はInitializer Agentが要件を200以上の機能に分解してJSONの機能リストやinit.shを作り、Coding Agentが毎回進捗を読み1機能だけ実装・テスト・git commit・進捗メモを繰り返す構成で、一度に全部やる破綻と早期の完了宣言を防ぐ
- フェーズ2はGAN発想で作る役と評価する役を分離する3 Agent構成。自己評価は甘くなるため、EvaluatorがPlaywrightで実アプリを操作して項目別に採点し、事例では6時間・約200ドルで動作するアプリが完成したとされる
- Sub-agentはロールプレイではなくコンテキスト分離のために使い、特定タスク専用の小さくクリーンなウィンドウにすることが効果的とされる

## リファレンス

- [Claude Code の超能力エンジン：Agent Harness を深く理解する - Qiita](https://qiita.com/ohe009528/items/3ffe660636a74d898646)

## 元情報

- https://qiita.com/ohe009528/items/3ffe660636a74d898646
