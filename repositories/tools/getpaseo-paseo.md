---
title: "getpaseo/paseo — 複数コーディングエージェントを並行編成するエージェント開発環境"
url: "https://github.com/getpaseo/paseo"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["ADE", "マルチエージェント", "Claude Code", "Codex", "worktree", "モバイル", "Stars約2.9万"]
source: "auto"
source_name: "GitHub / getpaseo"
added_date: "2026-12-29"
space_id: 269
---

# getpaseo/paseo — 複数コーディングエージェントを並行編成するエージェント開発環境

## 概要

複数のコーディングエージェントをデスクトップとモバイルから並行運用するオープンソースのエージェント開発環境（Stars約2.9万、Forks約3,700、2026-12-29時点、Apache-2.0）。常駐デーモンがエージェントプロセスを編成し、タスクごとにworkspaceとGit worktreeを分けてエージェント同士の上書きを防ぐ。Claude Code、Codex、Copilot、OpenCode、Cursor等を自分のスキルと設定のまま切り替えて使え、エージェントが別のエージェントを起動してメッセージを送るオーケストレーションも可能である。差分レビュー、ファイル編集、ターミナル、内蔵ブラウザでの確認、PRマージまでを分割ペインで行い、iOS／Androidアプリからも開始・レビュー・マージができる。CLI、TypeScript SDK、MCPサーバー、GitHub IssueやSlackやスケジュールから起動するPaseo Hubなど自動化の入口も広く、テレメトリなしでコードは自分のマシンに留まる設計である。

## 要点

- タスクごとにworkspaceとGit worktreeを分離し、複数エージェントの並行作業が互いに干渉しないようにするのが中核設計
- オーケストレーション: Paseo内のエージェントがworktreeを作り、別プロバイダのエージェントを起動してメッセージを送れる。スキルとして /paseo-handoff（文脈ごとの引き継ぎ）、/paseo-committee（2つの独立分析）等を提供
- 実行場所はノートPC、自宅サーバー、クラウドのいずれでもよく、直接接続・SSH・Tailscale・任意のE2E暗号化リレーでつなぐ
- 自動化: CLI、TypeScript SDK、MCPサーバーに加え、Paseo HubがGitHub Issue・Slackメッセージ・スケジュールからエージェントを起動する
- プラグインでPaseo自体を拡張でき、エージェントが画面やテーマや連携をプラグインとして作る。デスクトップ・Web・モバイルで再起動なしに導入できる

## リファレンス

- [リポジトリ（getpaseo/paseo）](https://github.com/getpaseo/paseo)
- [公式サイト（paseo.sh）](https://paseo.sh)

## 元情報

- https://github.com/getpaseo/paseo
