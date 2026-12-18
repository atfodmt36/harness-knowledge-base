---
title: "phuryn/mini-harness — 読んで学ぶための約1,400行の教育用ハーネス"
url: "https://github.com/phuryn/mini-harness"
category: "概念・基礎"
category_slug: "concepts"
frame: "repositories"
kind: "repo"
tags: ["教育用", "最小実装", "goalモード", "権限", "AIジャッジ", "コンパクション", "Terminal-Bench", "Stars約282"]
source: "user"
source_name: "GitHub / phuryn（Paweł Huryn, Product Compass）"
added_date: "2026-12-10"
space_id: 144
---

# phuryn/mini-harness — 読んで学ぶための約1,400行の教育用ハーネス

## 概要

「一座りで読める」ことを目的にした教育用エージェントハーネス（Stars約282、2026-12-10時点、MIT、2026-11公開）。中核はPython約1,400行＋依存3つながら、ツールループ、権限（AIジャッジ付き）、Agent Skills、MCP、サブエージェント、セッション再開、Anthropicのサーバ側コンパクションまで備え、最小ハーネスでは唯一級に /goal モード（検証コマンド＋別文脈レビュアー）を持つ。Terminal-Bench 2.1（89課題）で Claude Haiku 系 72.0 と10ハーネス中3位、最少の実行時間と低コストを記録し、全実行データも benchmarks/ に公開している。

## 要点

- 設計原則は「読むために作る」: フレームワークもプラグイン機構もなく、各部品は「それが無いと何が壊れたか」があるものだけ残す
- 作業者は自分を採点しない: /goal モードでは検証コマンドの通過と、新鮮な文脈のレビュアーの確認が揃って初めて完了になる
- 権限は人への確認か、小型の判定モデル（約0.3秒）へ。会話は追記専用で、送信済みを書き換えないことで思考とキャッシュを長時間セッションでも保つ
- 既存形式を再利用: Claude Code 向けに作った Skills と MCP サーバがそのまま動き、Zed 等へは ACP で接続する
- 他ハーネスとの比較表が秀逸: コード量・依存数・コンパクション方式・権限・goal モードの有無で mini-swe-agent、Pi、Codex CLI、Claude Code と並べて読める

## リファレンス

- [リポジトリ](https://github.com/phuryn/mini-harness)
- [解説記事（Product Compass）](https://www.productcompass.pm/p/build-your-own-agent-harness)

## 元情報

- https://github.com/phuryn/mini-harness
