---
title: "stablyai/orca — 自分のサブスクリプションでエージェント艦隊を回すADE（Agent Development Environment）"
url: "https://github.com/stablyai/orca"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["ADE", "マルチエージェント", "Claude Code", "Codex", "worktree", "モバイル", "Stars約22万"]
source: "auto"
source_name: "GitHub / stablyai"
added_date: "2026-12-29"
space_id: 267
---

# stablyai/orca — 自分のサブスクリプションでエージェント艦隊を回すADE（Agent Development Environment）

## 概要

自分のClaude CodeやCodex等のサブスクリプションをそのまま使い、複数のエージェント（ボット）を並行運用するためのオープンソースADE（Stars約22万、Forks約1.4万、2026-12-29時点、MIT）。Slack・Linear・GitHubからボットにバグ修正を頼むと、自分のマシンやリモート環境で作業してテスト済みPRとして戻す。タスクごとに並行worktreeで作業を分離し、大きなタスクはワーカーエージェントへ分割委任できる。差分レビュー、失敗したチェックやPRレビューコメントのエージェントへの差し戻し、スケジュール／トリガー実行、Markdownファイルによるボットの記憶（SOUL.md／MEMORY.md）まで備え、モバイルアプリから承認や返信もできる。対応エージェントはターミナルで動くCLIエージェント全般で、Claude Code、Codex、Cursor、Copilot、OpenCode等を広くカバーする。エージェント実行環境そのものを設計するハーネスの製品実装である。

## 要点

- Orca Bots: Slack・Linear・GitHubからボットに依頼すると、自分のClaude Code／Codexで作業しテスト済みPRを返す。作業はOrca上でレビュー・介入できる
- 並行worktreeでタスクごとに環境を分離し、大きなタスクは1つのエージェントが分割してワーカーエージェント群に委任し結果を集約するオーケストレーションを持つ
- Git連携: 差分からコミットメッセージやPRを下書きし、失敗したチェックやPRレビューコメントをエージェントへ送り返して修正させるフィードバックループがある
- ボットの記憶と人格はSOUL.md／MEMORY.mdという平文Markdownで管理され、人が読んで編集できる。スケジュール実行やPR作成・チェック失敗・Webhook等のトリガー実行も可能
- リモートサーバー、SSHホスト、worktree専用クラウドVMで実行でき、ノートPCがスリープしてもエージェントは動き続ける。モバイルアプリで要承認の通知を受けて返信できる

## リファレンス

- [リポジトリ（stablyai/orca）](https://github.com/stablyai/orca)
- [公式サイト（orca.dev）](https://orca.dev)

## 元情報

- https://github.com/stablyai/orca
