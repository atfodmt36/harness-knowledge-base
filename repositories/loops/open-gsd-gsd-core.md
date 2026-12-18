---
title: "open-gsd/gsd-core — コンテキスト劣化に抗うフェーズループ型SDD（旧 GSD）"
url: "https://github.com/open-gsd/gsd-core"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["GSD Core", "context rot", "フェーズループ", "fresh context", "STATE.md", "旧リポジトリStars約6.4万"]
source: "user"
source_name: "GitHub / Open GSD（旧 gsd-build/get-shit-done は移転済み）"
added_date: "2026-11-25"
space_id: 15
---

# open-gsd/gsd-core — コンテキスト劣化に抗うフェーズループ型SDD（旧 GSD）

## 概要

メタプロンプティング＋コンテキストエンジニアリング＋仕様駆動の軽量システム GSD の現行リポジトリ（旧 gsd-build/get-shit-done は Stars約6.4万でアーカイブされ、開発は Open GSD の gsd-core へ移転）。狙いは context rot（コンテキストが膨らむほど出力品質が落ちる現象）への対処で、重い調査・計画・実行はすべて新規コンテキストのサブエージェントに寄せ、メインセッションを軽く保つ。マイルストーンごとに Discuss→Plan→Execute→Verify→Ship の5段階ループを回す。

## 要点

- Execute は計画を並列ウェーブで実行し、各実行エージェントは 200k トークンの真新しいコンテキストから始める
- STATE.md や CONTEXT.md といった構造化成果物がセッション境界を越えて状態を持つ
- Verify 段階で作ったものを実際に歩いて確認し、完了宣言の前に修正計画を出す
- 対応ランタイムは Claude Code、Codex、OpenCode、Cursor、Copilot、Gemini系など広い。導入は npx @opengsd/gsd-core@latest

## リファレンス

- [現行リポジトリ gsd-core](https://github.com/open-gsd/gsd-core)
- [旧リポジトリ（移転元・アーカイブ済み）](https://github.com/gsd-build/get-shit-done)

## 元情報

- https://github.com/open-gsd/gsd-core
