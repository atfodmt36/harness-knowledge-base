---
title: "open-mercato/skills — 実製品から抽出した自律PR納品パイプライン（スキル74種）"
url: "https://github.com/open-mercato/skills"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["open-mercato/skills", "自律PR", "仕様駆動開発", "QAゲート", "コードレビュー", "CI/CD", "スキル", "Stars約288"]
source: "user"
source_name: "GitHub / Open Mercato"
added_date: "2026-12-12"
space_id: 154
---

# open-mercato/skills — 実製品から抽出した自律PR納品パイプライン（スキル74種）

## 概要

AIで作った実製品 Open Mercato（ERP、約120万行規模）から、製品固有部分を取り除いて抽出した企業向けAIエンジニアリング・スキル集（Stars約288、2026-12-12時点、MIT）。同ワークフローで手書き0行・約80万行のコード、マージ済みPR1,700件超、単体テスト4,000件・結合テスト730件、週次リリース、100人超の貢献者を回した実績を掲げる。スキル74種が plan→implement→review→QAゲート→merge のパイプラインを構成し、タスク指示・仕様・GitHub Issueの3入口が同じレビューループとQAゲートに合流する。仕様駆動の流れは Explore→Propose→Agree→Apply→Verify→Ship→Archive の7動詞で整理され、OpenSpec等が担わないレビュー・QA・マージのゲートまで含むのが特徴。PRを出さず staged 差分で止める staged-only ハーネスや、複数モデルによる cross-model jury レビューも備える。

## 要点

- 入口は3つ（タスク指示 om-auto-create-pr／仕様 om-auto-write-spec→om-auto-implement-spec／Issue om-auto-fix-issue）で、全て同じレビューループとQAゲートに合流する
- 仕様駆動フローは7動詞（Explore→Propose→Agree→Apply→Verify→Ship→Archive）。変更仕様は Delta（ADDED/MODIFIED/REMOVED＋WHEN/THENシナリオ）で書き、マージ時に living spec へ反映する
- PRを作るスキルは末尾に PR 参照行を残し、次のスキルがそれを引き継ぐ。既存PRがあれば重複を作らず続きから再開する
- 導入は npx skills add で22種以上のエージェント対応。/om-setup-agent-pipeline がリポジトリを点検して .ai/agentic.config.json と SDLC.md を生成し、全スキルがその設定を読む
- staged-only ハーネスは PR を出さず、検証済み staged 差分とPR本文案で停止する。cross-model jury（Claude＋Codex＋DeepSeek等の並列レビュー）と high-assurance プロファイル（盲検レビュー、リスク比例の検証）も選べる
- 実績の裏付けが明示されている: 手書き0行で約80万行、PR1,700件超、単体4,000件・結合730件のテスト、週次リリース（2026-12-12時点のREADME記載）

## リファレンス

- [リポジトリ（open-mercato/skills）](https://github.com/open-mercato/skills)
- [本体製品 Open Mercato](https://github.com/open-mercato/open-mercato)

## 元情報

- https://github.com/open-mercato/skills
