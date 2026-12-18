---
title: "【別枠・概念】長時間実行エージェントのためのハーネス設計（Anthropic）"
url: "https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "概念", "Anthropic", "長時間実行", "initializer agent", "進捗ファイル", "機能リスト"]
source: "user"
source_name: "Anthropic Engineering 公式"
added_date: "2026-11-25"
space_id: 22
---

# 【別枠・概念】長時間実行エージェントのためのハーネス設計（Anthropic）

## 概要

複数コンテキストウィンドウにまたがる長時間タスクで、セッションごとに記憶のないエージェントが一貫した進捗を出すためのハーネス設計（Anthropic公式）。失敗は2型に分解される: 一度に全部やろうとして文脈切れで半端に終わる型と、途中経過を見て「もう完成した」と早合点する型。解法は2役分担で、初回だけ環境を整える initializer agent（init.sh、進捗ファイル、機能リストの初期化と初回コミット）と、以降は1機能ずつ進めて綺麗な状態で終える coding agent に分ける。リポジトリではなく概念記事のため別枠に収録。

## 要点

- 機能リストは全機能を最初は failing としたJSONで持つ。状態の passes だけを書き換えさせ、テスト自体の削除・編集は強く禁止する（MarkdownよりJSONの方が不適切に書き換えられにくい）
- セッションの終わりは「マージ可能な状態」が基準: 進捗を説明付きでコミットし、進捗ファイルに構造化して残す。悪い変更は git で巻き戻せる
- 各セッションの開始手順を固定する: 作業場所の確認→gitログと進捗ファイルを読む→未完了の最優先機能を選ぶ→init.shで起動し基本のE2E確認をしてから着手
- テスト不足も主要な失敗: 完了宣言の前にブラウザ自動化で人間の操作としてE2E確認させることで、コードだけでは見えないバグを拾えた
- 残る論点: 単一の汎用エージェントか、テスト/QA/クリーンアップ等の専門エージェント分担かは未解決

## リファレンス

- [原典（Anthropic Engineering）](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [関連: コンテキストエンジニアリング（Anthropic）](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

## 元情報

- https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
