---
title: "Readme"
url: "https://git.tla.so/erickim/plugins/raw/commit/b64f02a456924867d0d293cdb2f94eaecd25b50a/pstack/README.md"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI Slop", "コードレビュー", "ループエンジニアリング", "Cursor"]
source: "auto"
source_name: "git.tla.so"
added_date: "2026-12-17"
space_id: 187
---

# Readme

## 概要

pstackは、Meta・Netflix・CursorやReact Core Teamでの経験を持つpotetoによる、Cursor向けスキル集のREADMEである。Cursorを実質的なエンジニアリングチームのように動かし、行数を増やすのではなく、より少なく検証可能な高品質コードを書くことを目的とする。中心となる`poteto-mode`がタスクに応じたプレイブックを選んで他スキルへ振り分け、並行エージェント実行や長時間の自律実行でも厳密さを保つ設計になっている。さらに個人の作業履歴からのカスタムモード生成や、役割ごとのモデル割り当ての設定も提供する。

## 要点

- 中心スキル`/poteto-mode`はタスク開始時の既定の入口で、Todoを開き原則インデックスを読み、タスクに合うプレイブックの手順をそのままコピーして他スキルへルーティングし、利用者と保守者向けに整理したunsloppedな返信を書く
- プレイブックは15種類で、調査（読み取り専用の疑問）、バグ修正（再現・根本原因特定・実行時証拠による修正）、性能改善（ベースラインに対する計測と改善）、自律実行、複数フェーズ／stacked PR計画などを含む
- 検証可能で高品質なコードを1エージェントに任せられる前提を作ることで、複数エージェントを並行起動するfearless parallelismを目指し、行数最大化ではなく、より少ない高品質なコードを志向する
- `/automate-me`は直近のトランスクリプトを掘り、実際の働き方から独自の`-mode`スキルを起草してpstack経由でルーティングさせる。基盤はpstackのまま個人化できる
- `/setup-pstack`は利用可能なモデルを検出し、コード・判断・レビューパネル等の役割とモデルの対応を常時適用ルールに書き出す。各スキルはそれを読み、ルールがなければ妥当なデフォルトにフォールバックする
- Cursorの`/loop`と組み合わせると長時間作業でも厳密さを保てるとされ、著者の流儀を端から端まで実行する`poteto-agent`サブエージェントも同梱される

## リファレンス

- [pstack README (git.tla.so)](https://git.tla.so/erickim/plugins/raw/commit/b64f02a456924867d0d293cdb2f94eaecd25b50a/pstack/README.md)
- [poteto (X)](https://x.com/poteto)

## 元情報

- https://git.tla.so/erickim/plugins/raw/commit/b64f02a456924867d0d293cdb2f94eaecd25b50a/pstack/README.md
