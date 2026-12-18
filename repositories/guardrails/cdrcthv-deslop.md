---
title: "cdrcthv/deslop — AI Slop を PR に届く前に止めるエージェントスキル"
url: "https://github.com/cdrcthv/deslop"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["deslop", "AI Slop", "コードレビュー", "認知負荷", "スキル", "Claude Code", "Cursor", "Copilot", "Stars 8（2026-11-25時点・新規）"]
source: "user"
source_name: "GitHub / cdrcthv"
added_date: "2026-11-25"
space_id: 39
---

# cdrcthv/deslop — AI Slop を PR に届く前に止めるエージェントスキル

## 概要

「Stop AI slop before it hits your PR」を掲げるエージェントスキル＋コマンド集（MIT、2026年10月公開の新しいリポジトリで、Stars 8とまだ小さい）。AIが作りがちな +1000/-1000 の巨大差分、既存ヘルパーの再発明、段落級の冗長コメント、1フォルダへの大量集約といった「読む気を失わせ、そのままマージされる」出力を、生成時点のルールで抑える。変更は1関心事・約300行以下に小さく保ち、書く前に既存コードを検索して再利用し、コメントは「なぜ」を1行だけ、変更ごとに10秒サマリ（何を変えたか・どこを見るか・どうテストするか）を付けるのが中核ルール。レビューする側の認知負荷を、生成する側の規律で下げる設計。

## 要点

- 生成時のルール: 小さな変更（1関心事、約300行以下、それ以上は短い計画を先に提示）、書く前に既存コードを検索して再利用、関係ない書き換えや整形をしない、コメントは理由を1行だけ、フォルダは機能単位・ファイルは短く・名前は自明に
- 既存コードベースの棚卸しコマンド群: /deslop-audit（読み取り専用スキャン→優先順位付き計画を .deslop/audit.md へ）、/deslop-review（マージ前レビュー）、/deslop-deadcode、/deslop-dupes（重複関数の統合）、/deslop-comments（ノイズコメント削除）、/deslop-split（約300行超のファイル分割）、/deslop-simplify（不要な抽象の除去）
- 編集系コマンドの安全設計: まず検出結果を一覧して人が選び、専用ブランチで小さなステップずつ直し、前後でテストを回して1コミットで止まる
- 導入: npx github:cdrcthv/deslop でスキルと /deslop-* コマンドを一括導入（Claude Codeが既定、Cursor / Copilot / AGENTS.md追記にも対応）。インストールなしで npx github:cdrcthv/deslop report とすれば、長大ファイルと混雑フォルダの棚卸しだけもできる

## リファレンス

- [リポジトリ（cdrcthv/deslop）](https://github.com/cdrcthv/deslop)
- [実践紹介: The AI Code Review Loop（/code-review → /simplify → /deslop → /commit-pr）](https://bnapier.dev/writing/ai-code-review-loop/)

## 元情報

- https://github.com/cdrcthv/deslop
