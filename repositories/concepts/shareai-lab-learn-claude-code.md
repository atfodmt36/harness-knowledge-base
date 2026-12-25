---
title: "shareAI-lab/learn-claude-code — Claude Code型ハーネスを0から作る17課の教材"
url: "https://github.com/shareAI-lab/learn-claude-code"
category: "概念・基礎"
category_slug: "concepts"
frame: "repositories"
kind: "repo"
tags: ["教材", "ハーネス構築", "Claude Code", "エージェントループ", "Hooks", "MCP", "メモリ", "Stars約8.2万"]
source: "auto"
source_name: "GitHub / shareAI-lab"
added_date: "2026-12-25"
space_id: 245
---

# shareAI-lab/learn-claude-code — Claude Code型ハーネスを0から作る17課の教材

## 概要

「Bash is all you need」を掲げ、Claude Code のようなエージェントハーネスを0から1まで組み立てる教材リポジトリ（Stars約8.2万、Forks約1.3万、2026-12-25時点、MIT、日本語READMEあり）。出発点の主張は「Agency（知覚・推論・行動の能力）はモデルの訓練から生まれ、コードの編成からは生まれない。作れるのはハーネス＝モデルが働く環境であり、Agent = Model + Harness」という整理で、ハーネスを Tools＋Knowledge＋Observation＋Action Interfaces＋Permissions と定義する。現行トラックは17課の段階構成で、エージェントループ、ツール使用、権限、hooks、TodoWrite、サブエージェント、スキル読み込み、文脈圧縮、メモリ、タスクシステム、バックグラウンドタスク、cron、エージェントチーム、MCPプラグイン、統合ハーネス、ワークフロー実行基盤、ゴールループを1機構ずつ実装して積み上げる。ハーネスの中身をブラックボックスでなく自分の手で再現して理解するための原典級教材。

## 要点

- 定義が明快: ハーネスエンジニアの仕事は、ツールの実装、知識の精選（必要時に読む）、文脈の管理（サブエージェント、圧縮、タスクによる永続化）、権限の制御（サンドボックス、承認、信頼境界）、軌跡データの収集、の5つ
- 17課は各課が1つのハーネス機構だけを分離して実装する progressive 構成で、s15 で累積した実行基盤を統合し、s16 ワークフロー編成、s17 ゴールループ（完遂ループ）を学ぶ
- Claude Code の本質を「1つのエージェントループ＋ツール＋オンデマンドのスキル読み込み＋文脈圧縮＋サブエージェント＋依存グラフ付きタスク＋チーム連携＋権限＋hooks＋メモリ＋MCP」と分解して示す
- 旧12課トラックも残され、現行トラックへの対応表がある。姉妹教材として常時稼働アシスタント化のチュートリアルや、後継の Kode Agent CLI／SDK への導線もある

## リファレンス

- [リポジトリ（shareAI-lab/learn-claude-code）](https://github.com/shareAI-lab/learn-claude-code)
- [関連リポジトリ: anthropics/claude-code](https://github.com/anthropics/claude-code)

## 元情報

- https://github.com/shareAI-lab/learn-claude-code
