---
title: "【実践事例・公開リポジトリなし】Claudeのハーネスの作り方 — 止まる条件を先に決める自作ハーネス（Umezawa LLC）"
url: "https://umezawa.pro/articles/claude-code-autopilot-harness/"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "ハーネス", "Hooks", "止まる条件", "Claude Code", "ローカルCI", "自律実行"]
source: "auto"
source_name: "umezawa.pro / Umezawa LLC"
added_date: "2026-12-24"
space_id: 236
---

# 【実践事例・公開リポジトリなし】Claudeのハーネスの作り方 — 止まる条件を先に決める自作ハーネス（Umezawa LLC）

## 概要

複数のリポジトリを並行して育てる筆者が、自作のClaude Codeプラグイン「harness」（非公開）の設計と作り方を、写して使える最小テンプレート付きで解説した実践記事（2026年11月時点のClaude Code仕様に基づく）。中核の考え方は「どこで止まって人に聞くか（止まる条件）を先に文書にすること」で、/harness:autopilot 3 と打つとロードマップの次の3項目について仕様案→実装計画→実装・テスト・PR→検証→マージまで進み、人に聞くのは docs/escalation.md に書いた条件（お金がかかる、取り消せない、プロダクト判断が要る等）に当たったときだけになる。ハーネスは5部品（ロードマップ、役割分担、止まる条件、守り＝フックと権限、検証＝ローカルCI）で構成され、作る役と判定する役をサブエージェントで分ける。GitHub Actionsを使わず、検証は手元で実行して結果をコミットのチェックとして付ける構成も特徴。

## 要点

- 止まる条件（エスカレーション条件）を docs/escalation.md に先に文書化し、当たらないことは技術リードの判定で進める。マージ条件も「ローカルCI成功・他チェック成功・要修正指摘なし・技術リード判定が『進める』・人に聞く条件に当たらない」の全充足として明文化する
- 役割は進行役（自分では実装もレビューもしない）・実装役（専用worktreeで段階ごとに報告して止まる）・技術リード（Edit/Writeを持たず、報告を信じず差分とCIを自分で確かめて固定書式で判定）・評価役に分ける
- 守りはお願いではなく仕組みで：PreToolUseフックで認証情報・既定ブランチ・デプロイ操作を deny し、権限設定で単純な禁止を担う。「守られないと困るものほどフック側へ移す」が使い分けの原則
- 最小構成は CLAUDE.md＋ロードマップと止まる条件の2文書＋フック1本から始められる。ロードマップには人にしかできない作業を自動選択から外す「待ち」状態を用意する
- 聞き方も設計対象：状況3行以内、選択肢2〜4個でおすすめを先頭に、1回4問まで。答えは決定記録に残して同じことを二度聞かせない

## リファレンス

- [Claudeのハーネスの作り方｜CLAUDE.md・フック・止まる条件の最小構成（Umezawa LLC）](https://umezawa.pro/articles/claude-code-autopilot-harness/)

## 元情報

- https://umezawa.pro/articles/claude-code-autopilot-harness/
