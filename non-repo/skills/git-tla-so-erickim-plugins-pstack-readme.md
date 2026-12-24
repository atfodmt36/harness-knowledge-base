---
title: "pstack"
url: "https://git.tla.so/erickim/plugins/raw/commit/881e794248cd8d3855807abd7e48f2083809d175/pstack/README.md"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "AI Slop", "ループエンジニアリング", "Cursor", "スキル", "プレイブック"]
source: "auto"
source_name: "git.tla.so"
added_date: "2026-12-24"
space_id: 232
---

# pstack

## 概要

Cursor向けスキル集pstackのREADME。Meta、Netflix、CursorやReact Compilerでの経験を持つpoteto氏が日常的に使う進め方を再利用可能にし、エージェントを実質的なエンジニアリングチームとして動かすことを目指す。中心の`/poteto-mode`が課題に応じたプレイブックと原則を適用し、コード量ではなく検証可能で高品質かつ少ないコードを重視する。個人の作業履歴から独自モードを作る仕組みや、長時間の自律実行との併用も示される。

## 要点

- 中心スキル`/poteto-mode`はタスク開始時にTodoリストを開き、冒頭で原則インデックスを読み、課題に合うプレイブックを選んで手順を逐語的にTodoへ写し、段階に応じて他スキルへルーティングする
- プレイブックは14種で、調査（読み取り専用）、バグ修正（再現・根本原因・実行時証拠による修正）、性能改善（ベースラインに対する計測と改善）、ランタイム・フォレンジクス、計装、自律実行などを含む
- 原則は1原則1件の短いスキル19件として切り出され、`poteto-mode`内にインラインで索引化されて開始時に読まれるほか、他スキルから個別に参照できる
- `/automate-me`は直近のトランスクリプトを掘り起こし、利用者自身の働き方から独自の`-mode`スキルを起草する。pstackを土台に残したまま個人化できる
- `poteto-agent`サブエージェントも同梱され、親エージェントから起動すると作業前に`poteto-mode`全文と原則インデックスを読む。検証可能なコードへの信頼を前提に複数エージェントの並列化を狙う
- Cursorの`/loop`と組み合わせると長時間の自律実行でも厳密さを保てるとし、成果は利用者と保守者の双方に向けたunsloppedな返信として書く。行数最大化ではなく、より少なく高品質なコードが目標

## リファレンス

- [pstack README（原文）](https://git.tla.so/erickim/plugins/raw/commit/881e794248cd8d3855807abd7e48f2083809d175/pstack/README.md)
- [poteto（作者、X）](https://x.com/poteto)

## 元情報

- https://git.tla.so/erickim/plugins/raw/commit/881e794248cd8d3855807abd7e48f2083809d175/pstack/README.md
