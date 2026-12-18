---
title: "HKUDS/CLI-Anything — あらゆるソフトウェアをエージェントネイティブにするCLIハーネス生成器"
url: "https://github.com/HKUDS/CLI-Anything"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["CLI-Anything", "HKUDS", "エージェントネイティブ", "CLIハーネス", "CLI-Hub", "SKILL.md", "Stars約7.3万"]
source: "user"
source_name: "GitHub / HKUDS（香港大学 Data Intelligence Lab）"
added_date: "2026-12-11"
space_id: 149
---

# HKUDS/CLI-Anything — あらゆるソフトウェアをエージェントネイティブにするCLIハーネス生成器

## 概要

「すべてのソフトウェアをエージェントネイティブに」を掲げる、香港大学 HKUDS のリポジトリ（Stars約7.3万、2026-12-11時点、Apache-2.0）。コーディングエージェントにプラグイン／スキルとして入れ、対象ソフトウェアのソースを渡すと、7フェーズのパイプライン（ソース解析とGUI操作のAPI対応付け→コマンド設計→Click製CLI実装（REPL、JSON出力、undo/redo）→テスト計画→テスト作成→文書化→パッケージ化）で、そのソフト専用のコマンドラインハーネスを自動生成する。生成済みCLIの配布・検索は CLI-Hub が担い、Blender、GIMP、LibreOffice、ComfyUI、n8n 等の agent-harness が多数同梱される。GUI操作ではなく決定論的なCLIをエージェントの道具にする、というツール設計側のハーネス実例。

## 要点

- 生成の型は HARNESS.md として標準プレイブック化され、生成CLIごとに SKILL.md も作られるため、スキル対応エージェントが発見・導入まで自律的に行える
- 対応プラットフォームが広い: Claude Code、Codex、Cursor、OpenCode、Goose、Copilot CLI 等にプラグイン／スキルとして入る
- 生成CLIは実ソフトのバックエンドを叩く「本物の統合」をうたい、単体テストとE2Eの証跡をパイプラインに含める
- 制約も明記: 生成はフロンティア級モデルに依存し、ソースコードがあると最もよく働き、反復的な手直しが要る場合がある
- CLI-Hub（pip install cli-anything-hub）で生成済み・第三者CLIを横断して探し、導入・更新できるレジストリ運用まで含む

## リファレンス

- [リポジトリ](https://github.com/HKUDS/CLI-Anything)
- [CLI-Hub](https://clianything.cc/)

## 元情報

- https://github.com/HKUDS/CLI-Anything
