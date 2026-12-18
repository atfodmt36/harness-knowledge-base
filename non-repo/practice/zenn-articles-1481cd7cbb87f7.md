---
title: "【別枠・実践事例】スクラムからAI-DLCへ — AI駆動で開発プロセス自体を作り替えた実践（Zenn）"
url: "https://zenn.dev/yydevelop/articles/1481cd7cbb87f7"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "AI-DLC", "AI駆動開発", "開発プロセス", "スクラム", "コマンド化", "Claude Code"]
source: "user"
source_name: "Zenn / yydevelop"
added_date: "2026-11-25"
space_id: 34
---

# 【別枠・実践事例】スクラムからAI-DLCへ — AI駆動で開発プロセス自体を作り替えた実践（Zenn）

## 概要

スクラムを導入したチームが、生成AIで実装速度が10倍以上になった結果、2週間スプリント等の時間枠前提が合わなくなり、AI-DLC（AI-Driven Development Lifecycle）へ移行した実践記録。AI-DLC の階層は Intent（Epic級）→ Unit（機能ブロック）→ Bolt（6〜8時間の最小実装サイクル）で、ストーリーポイントとベロシティは廃止。重要な実装上の工夫は、AI-DLC のイベントをコマンド化して .claude/commands に置き、Claude Code と Cursor の両方から対話的に実行できるようにした点。プロセスの話をエージェントの実行単位に落とした事例として読める。

## 要点

- 問題の本質はツールではなく時間枠: 人間の速度前提のスプリント設計が、AIで並行処理できるようになると合わなくなる
- Mob Elaboration を3モード（初回プランニング、リファインメント、デイリー）で段階的に詳細化し、調査駆動設計で実装を高速化
- SPEC駆動の流れを継承し、Unit 単位のフィードバックで設計ドキュメントの陳腐化を防ぐ
- 記事自身も、AI-DLC への全面移行だけが解ではなく、既存のスクラムやアジャイルに AI を組み込む進化もあり得ると留保している

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/yydevelop/articles/1481cd7cbb87f7)

## 元情報

- https://zenn.dev/yydevelop/articles/1481cd7cbb87f7
