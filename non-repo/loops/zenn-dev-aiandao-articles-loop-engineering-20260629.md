---
title: "ループエンジニアリング入門:自分をループの外に出す"
url: "https://zenn.dev/aiandao/articles/loop-engineering-20260629"
category: "ループ・自律実行"
category_slug: "loops"
frame: "non-repo"
kind: "concept"
tags: ["ループエンジニアリング", "ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "コードレビュー"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-23"
space_id: 227
---

# ループエンジニアリング入門:自分をループの外に出す

## 概要

プロンプト、コンテキスト、ハーネスに続く概念としてループエンジニアリングを解説し、人間がエージェントに指示する側から、自動で指示・検証・継続する仕組みを設計する側へ移る転換を説く記事。ハーネスの一回実行に対し、タイマー起動、サブエージェントの分業、状態ファイルによる会話をまたぐ記憶がループを分けると整理する。朝のトリアージループを例に発見から検証・保存・再スケジュールまでの一周を示し、誤った状態が蓄積する固有のリスクも指摘する。

## 要点

- 定義は「自分がエージェントにプロンプトする人」から外れ、代わりにプロンプトするシステムを設計すること。2026年6月にPeter Steinberger、Boris Cherny、Addy Osmaniがほぼ同時に同じ転換を語ったと紹介される
- プロンプト／コンテキスト／ハーネス／ループは置き換えではなく4層の積み重ねで、扱う単位が一文→コンテキストウィンドウ→一回の実行→自走するループへ拡大する
- ハーネスとループを分けるのは、タイマーで起動する、ヘルパーのサブエージェントをspawnする、自分の出力を次の入力に回す（stateファイルによる会話をまたぐ記憶）の3点
- ループの一周はDiscovery（仕事の発見）／Handoff（隔離して受け渡し）／Verification（検証）／Persistence（状態保存）／Scheduling（次回への送り返し）の5動作からなり、どれを落としても回らないか空転する
- 支える部品としてAutomations、Worktrees、Skills（SKILL.md）、Connectors（MCP経由の外部接続）、Sub-agents等が各動作に対応する。朝のトリアージ例ではCI失敗・issue・commitをskillが読み、findingごとにworktreeを分け、下書き役とレビュー役を分担させ、PR作成まで自動化し、手に負えないものだけinboxで人間を待つ
- 固有のリスクとして、誤読がstateファイルに書かれ翌日「確定した事実」として読み戻され蓄積する点が挙げられる。Discoveryが品質の天井を決め、Verificationは唯一「No」と言える最も省けない動作とされる

## リファレンス

- [ループエンジニアリング入門:自分をループの外に出す（Zenn）](https://zenn.dev/aiandao/articles/loop-engineering-20260629)

## 元情報

- https://zenn.dev/aiandao/articles/loop-engineering-20260629
