---
title: "disler/claude-code-hooks-mastery — Claude Code hooks 全13イベントの実装リファレンス"
url: "https://github.com/disler/claude-code-hooks-mastery"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Hooks", "Claude Code", "ガードレール", "PreToolUse", "PostToolUse", "検証", "Stars約4,000"]
source: "user"
source_name: "GitHub / disler"
added_date: "2026-11-25"
space_id: 43
---

# disler/claude-code-hooks-mastery — Claude Code hooks 全13イベントの実装リファレンス

## 概要

Claude Code の hooks を体系的に実装した学習用リポジトリ（Stars約4,000、2026-11-25時点）。全13種のライフサイクルイベント（PreToolUse、PostToolUse、Stop、SessionStart、UserPromptSubmit 等）を実装し、各イベントのペイロードと、終了コード／JSON出力による制御（ブロック可否）を整理している。実務で効く部品として、PreToolUse での危険コマンド遮断、PostToolUse のバリデータ（Ruff による lint、ty による型チェックを編集直後にエージェントへ返す）があり、「お願いベースの指示を決定論的な仕組みに変える」ための型が揃う。フックは uv の単一ファイル Python スクリプトで書き、本体コードベースから分離する構成。

## 要点

- イベントごとの制御可否が一目で分かる: PreToolUse と Stop はブロック可能、PostToolUse は実行後なのでフィードバック専用、SessionStart は文脈注入用
- validators の発想が AI Slop 対策に直結する: 編集のたびに lint と型チェックを PostToolUse で回し、結果をエージェント自身に返して直させる（人間が見る前に機械が直す）
- UserPromptSubmit はプロンプト検証・ログ・文脈注入に使える。SessionStart で git 状態や文脈ファイルを読み込む型も収録
- 注意: フックは自分の権限と資格情報で動く。信頼できないリポジトリの settings.json は必ず中身をレビューしてから使う（公式ドキュメントも同じ警告）

## リファレンス

- [リポジトリ](https://github.com/disler/claude-code-hooks-mastery)

## 元情報

- https://github.com/disler/claude-code-hooks-mastery
