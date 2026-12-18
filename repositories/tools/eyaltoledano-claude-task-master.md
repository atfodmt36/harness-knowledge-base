---
title: "eyaltoledano/claude-task-master（Task Master AI）— PRDを依存関係付きタスクグラフに変える"
url: "https://github.com/eyaltoledano/claude-task-master"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["Task Master", "PRD", "タスク分解", "依存関係", "MCP", "Stars約2.9万"]
source: "user"
source_name: "GitHub / Eyal Toledano, RalphEcom（Hamster）"
added_date: "2026-11-25"
space_id: 13
---

# eyaltoledano/claude-task-master（Task Master AI）— PRDを依存関係付きタスクグラフに変える

## 概要

PRD（製品要求文書）を解析して依存関係付きのタスク群に分解し、「次にやるべきタスク」を提示しながらAI開発を進めるタスク管理システム（Stars約2.9万、2026-11-25時点、MIT＋Commons Clause）。MCPサーバとしてエディタから使う形が推奨で、Cursor、Claude Code、Windsurf、VS Codeなどに対応する。タスクの展開（サブタスク化）、複雑度分析、調査コマンド、タグによる作業系統の分離などを備え、方法論フレームワークの「計画・分解」部分だけを道具として切り出した存在。

## 要点

- 中核の動き: PRDを .taskmaster/docs/prd.txt に置いて parse すると依存関係つきタスクが生成され、next で次の一手が分かる
- モデルは main/research/fallback の3役を設定でき、Claude Code や Codex CLI を使えばAPIキーなしでも動かせる
- MCPツールの読み込みは all/standard/core のモードで調整でき、コンテキスト節約の配慮がある
- ライセンスは MIT＋Commons Clause で、ホスト型サービスとしての再販は制限される点に注意

## リファレンス

- [リポジトリ](https://github.com/eyaltoledano/claude-task-master)
- [公式ドキュメント](https://tryhamster.com)

## 元情報

- https://github.com/eyaltoledano/claude-task-master
