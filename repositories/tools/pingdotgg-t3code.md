---
title: "pingdotgg/t3code — Claude CodeやCodexをどの端末からでも操るオープンソースの制御面"
url: "https://github.com/pingdotgg/t3code"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["エージェント制御", "Claude Code", "Codex", "マルチエージェント", "モバイル", "Tailscale", "Stars約11.6万"]
source: "auto"
source_name: "GitHub / pingdotgg"
added_date: "2026-12-29"
space_id: 268
---

# pingdotgg/t3code — Claude CodeやCodexをどの端末からでも操るオープンソースの制御面

## 概要

Claude Code、Codex、OpenCode、Copilot等複数のコーディングエージェントを、自分のマシン上で動かしたままデスクトップ・Web・スマートフォンから統一操作できるオープンソースの制御面（コントロールプレーン）（Stars約11.6万、Forks約1.9万、2026-12-29時点、MIT）。トークンの再販はせず、利用者が既にサインインしているエージェントをそのまま駆動する。スレッドの途中でモデルを切り替えたり、ClaudeからCodexへタスクを引き継がせたりでき、各スレッドは専用worktreeで作業し、差分レビューからコミット・push・PR作成まで一操作で行える。リモート接続はLAN、Tailscale、またはT3 Connectに対応し、外出先のスマートフォンから次のステップを承認できる。エージェントの実行・承認・レビューを一つの面に集約するハーネスの運用層の代表例である。

## 要点

- 複数エージェントを1つのインターフェースに集約: スレッド途中のモデル切替や、Claude→Codexのようなエージェント間の引き継ぎができる
- Git統合: スレッドごとにworktreeを割り当て、差分レビュー、コミット、push、PR作成までを一操作で行う
- リモート対応: 1つのサーバーにデスクトップ・Web・モバイルの全クライアントが同じスレッドを表示し、スマートフォンから承認できる。接続はLAN／Tailscale／T3 Connect
- 自分のサブスクリプションを使う設計で、トークンの再販はしない。導入済みでサインイン済みのエージェントが1つあれば使える
- 対応エージェントはClaude Code、Codex、OpenCode、Grok Build、Antigravity、Kiro、Pi、CopilotほかACPエージェント全般

## リファレンス

- [リポジトリ（pingdotgg/t3code）](https://github.com/pingdotgg/t3code)
- [公式サイト（t3.codes）](https://t3.codes)

## 元情報

- https://github.com/pingdotgg/t3code
