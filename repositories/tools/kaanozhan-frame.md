---
title: "kaanozhan/Frame — 仕様駆動とChiefエージェントを備えたADE（エージェント開発環境）"
url: "https://github.com/kaanozhan/Frame"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["ADE", "仕様駆動開発", "マルチエージェント", "git worktree", "Claude Code", "Codex", "Stars約470"]
source: "auto"
source_name: "GitHub / kaanozhan"
added_date: "2026-12-23"
space_id: 230
---

# kaanozhan/Frame — 仕様駆動とChiefエージェントを備えたADE（エージェント開発環境）

## 概要

Claude CodeとCodexのためのオープンソースのデスクトップワークスペース「Frame」（Stars約470、2026-12-23時点、Apache-2.0、コミット約1,400件）。ADE（Agentic Development Environment）を名乗り、計画が永続的で共有されるプロジェクトコンテキストになる仕様駆動の環境を提供する。各ワークスペースは専用ブランチとgit worktreeを持ち、複数エージェントを並べて走らせ、常駐のChiefエージェントが全ターミナルを見てタスクを配り、権限プロンプトへの回答やレビュー待ちへの振り分けまで担う。仕様は spec.md／plan.md／tasks.md／outcome.md の4ファイルで .frame/ に置かれ、新しいセッションが最初に読む記憶になる。エージェントは自分のLinuxサーバー上でも動かし続けられ（SSHトンネルのみ、Frameのクラウドを経由しない）、既存のClaude Code／Codexのログインをそのまま使う。書くものはすべてプレーンファイルで、既存のCLAUDE.mdやAGENTS.mdには触れない。

## 要点

- Chiefエージェント（固定のClaude Codeセッション）が全ターミナルの状態を読み、指示送信・権限プロンプトへの回答・新規タスクの委任を行う。既定はユーザーガイド付きで送信・回答のたびにカードで承認を待ち、恒久的な権限付与は常時確認する
- 仕様駆動ワークフローは4ファイル構成（spec／plan／tasks／outcome）。タスク完了ごとにエージェントが outcome.md へ「何が出荷され、計画と何が違ったか」を追記し、意図と現実の間の物語を残す
- 状態の正本は .frame/ 以下のMarkdownとJSON（AGENTS.md、PROJECT_NOTES.md、tasks.json、specs/）。gitコミットを「本当に終わったと分かる唯一の瞬間」としてタスクとノートを更新する設計
- ワークスペースごとにブランチ＋worktree＋ターミナルを持ち、変更レビュー（行コメントをエージェントへ送信）からPR作成までを同じ画面で行う。エージェント自身はpushせず、pushとPRは人間のクリックで行う
- セルフホスト版は自分のLinuxサーバーでエージェントを動かし続けられ、ノートPCを閉じても作業が続き、再接続するとライブセッションに戻れる

## リファレンス

- [リポジトリ（kaanozhan/Frame）](https://github.com/kaanozhan/Frame)
- [公式サイト（frame.cool）](https://frame.cool/)

## 元情報

- https://github.com/kaanozhan/Frame
