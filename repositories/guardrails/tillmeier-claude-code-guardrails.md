---
title: "tillmeier/claude-code-guardrails — 実害から作った事故由来ガードレールhooksと納品ループ"
url: "https://github.com/tillmeier/claude-code-guardrails"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Hooks", "ガードレール", "PreToolUse", "PostToolUse", "コードレビュー", "Claude Code", "Stars約28"]
source: "user"
source_name: "GitHub / tillmeier"
added_date: "2026-12-17"
space_id: 192
---

# tillmeier/claude-code-guardrails — 実害から作った事故由来ガードレールhooksと納品ループ

## 概要

個人設定から切り出したClaude Code向けガードレール集（Stars約28、2026-12-17時点、MIT）。モデルの判断の外で動くhooksが、一括git addやWHERE句なしSQL、pkill等の危険操作を実行前に遮断し、セッション開始時のコミット記録、文脈圧縮前の状態スナップショットと復元、編集後の整形を行う。コマンド側は plan→implement→verify→critical-review→crosscheck の納品ループで、critical-reviewはタスク説明を見せない独立レビュアー（Codex CLI等）にdiffだけを渡す。フックのコスト実測と35件のbatsテストがあり、hooksを重点テーマとする実践部品として具体的。

## 要点

- PreToolUseガード: git add -A等の無指定一括ステージングと commit -a、DROPやWHEREなしDELETE等のSQL、pkill/killall/pgrep -f を、コマンドチェーンや置換の中でも検出して遮断
- 文脈の連続性: SessionStartで開始時点のHEADと既存の汚れを記録し、PreCompactで引き継ぎを保存、圧縮直後にその末尾を文脈へ戻す
- PostToolUseでプロジェクト自身のフォーマッタ（Biome/Prettier/black等）を編集ファイルだけに実行し、整形をエージェントへ返さない
- 独立レビュー: /critical-review は brief を見せない読み取り専用レビュアーにこのセッションのdiffだけを渡し、自分の作業を自分でレビューしない。レビュアー不在時は明確に止まる
- フックは純bashの事前フィルタで無関係な呼び出しでは数ミリ秒に抑え、終了コード（2=ブロック）をテストで assert する

## リファレンス

- [リポジトリ（tillmeier/claude-code-guardrails）](https://github.com/tillmeier/claude-code-guardrails)

## 元情報

- https://github.com/tillmeier/claude-code-guardrails
