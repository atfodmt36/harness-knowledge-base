---
title: "mksglu/context-mode — ツール出力を文脈に入れないコンテキスト節約プラグイン"
url: "https://github.com/mksglu/context-mode"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["context-mode", "コンテキストエンジニアリング", "hooks", "MCP", "SQLite", "Claude Code", "Codex", "Stars約3.6万"]
source: "user"
source_name: "GitHub / mksglu"
added_date: "2026-12-11"
space_id: 150
---

# mksglu/context-mode — ツール出力を文脈に入れないコンテキスト節約プラグイン

## 概要

コーディングエージェントのツール出力をコンテキストウィンドウに入れないための、無料・ローカル実行のプラグイン（Stars約3.6万、2026-12-11時点、ライセンスは ELv2 のソースアベイラブル）。ファイル読み・コマンド実行・ページ取得をローカルのサンドボックスで処理し、全出力は手元の SQLite（FTS5）索引に保持して、エージェントには要求した部分だけを返す。生出力10KB以上のベンチ行では、返答の中央値が99.4%小さくなったとしている。Claude Code、Codex、Gemini CLI、OpenCode、Copilot CLI 等11種のエージェントに対応し、各エージェントへ hooks・MCPサーバ・スキルの形で入る。コンテキストエンジニアリングを「書く量の工夫」から「実行場所の工夫」に移した部品。

## 要点

- Code Mode: データをエージェントに読ませず、短いスクリプトを書かせてサンドボックスで実行し、印字された結果だけが文脈に入る
- テレメトリなし・索引は ~/.context-mode にプロジェクトごと保持・オフライン動作、とプライバシー設計を明示。ネットワーク呼び出しの一覧も公開している
- 導入はエージェントごとに専用コマンドがあり、doctor（/ctx-doctor）で導入状態を検査できる。セットアップ自体が修復も兼ねる設計
- 検証方法が厚い: 実バイナリの各エージェントでフック発火を確認し、CIで全11エージェント分の setup・doctor・hook・MCP ハンドシェイクを回している（HOOKS-FIRE.md）
- 注意: プラグイン本体は無料だが、会話全体を対象にするホスト型の Context Mode Gateway は別サービス（有料）。ライセンスは ELv2 で OSI オープンソースではない

## リファレンス

- [リポジトリ](https://github.com/mksglu/context-mode)

## 元情報

- https://github.com/mksglu/context-mode
