---
title: "On pstack: inside Lauren Tan’s agentic engineering package"
url: "https://thetokendepartment.com/guides/on-pstack/"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "ループエンジニアリング", "AI Slop", "コードレビュー", "Claude Code"]
source: "auto"
source_name: "thetokendepartment.com"
added_date: "2026-12-24"
space_id: 233
---

# On pstack: inside Lauren Tan’s agentic engineering package

## 概要

Lauren Tanが作成したエージェント工学パッケージpstackの内部構造を解説したガイド。CursorとClaude Code向けのインストーラを備えつつ、中身はMarkdownのプレイブック・原則・スキルであり、他のハーネスにも適用できる設計になっている。実行時はリードチャットが`/poteto-mode`で22本からタスクに合うプレイブックを選び、手順をTodo化して全体を統括し、限定された作業だけを新規の`poteto-agent`に委任して差分と実出力を検証する。全委任先に24原則を読ませることで汎用サブエージェント利用時のルール欠落とドリフトを防ぎ、36の専門スキルを必要時に呼び出す。

## 要点

- 初回に`/setup-pstack`で役割ごとのモデル割り当てを行い、通常は`/poteto-mode`で厳密な作業を開始する（迷う場合は`/poteto-help`）。Cursor向け`/add-plugin pstack`とClaude Code向け`harness/pstack/`のネイティブインストーラが用意され、同じMarkdownのプレイブック・原則・スキルは他のコーディングハーネスやエージェントSDKにも移植できる
- リードチャットがループを所有する：タスクに合うプレイブックを選び、手順をそのままTodoリストにコピーし、`poteto-agent`ワーカーを起動して、すべての差分と実際の出力を確認する
- リード自身がプレイブックを回し、プレイブック実行自体を委任しない。実装・調査・レビューなど境界の明確な手順だけを新規の`poteto-agent`に委任し、汎用サブエージェントで代用すると原則が抜けてドリフトするため、各委任先はコードに触る前に`poteto-mode`と24原則の索引を読む
- 作業は22本のプレイブック（例：Build and change 4本、Diagnose and improve 5本）で駆動され、全委任先を24原則が統制する。原則は`poteto-mode`内に索引として埋め込まれ、リードとワーカーの双方が発動条件を共有できる
- 36の専門スキルはオンデマンド／プレイブック手順から自動で呼ばれ、`why`、`architect`、`arena`、`swarm`、`interrogate`、`unslop`、`no-comments`、`technical-writing`、`tdd`等を含む。レビュー前の`no-comments`では読み取り専用の`comment-sicko`がコメントを監査する
- 独立したPR用スラッシュスキルはなく、PRとスタックマージは`watch-pr`に支えられた5本の出荷用プレイブックで`poteto-mode`が駆動する。`setup-pstack`では役割→モデルと推論予算（上限xhigh）の対応を決める

## リファレンス

- [On pstack: inside Lauren Tan’s agentic engineering package](https://thetokendepartment.com/guides/on-pstack/)

## 元情報

- https://thetokendepartment.com/guides/on-pstack/
