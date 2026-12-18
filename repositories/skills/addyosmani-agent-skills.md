---
title: "addyosmani/agent-skills — DEFINEからSHIPまで、ライフサイクル全体を覆う本番級スキル26種"
url: "https://github.com/addyosmani/agent-skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Addy Osmani", "agent-skills", "ライフサイクル", "品質ゲート", "Stars約12万"]
source: "user"
source_name: "GitHub / Addy Osmani（Google Chromeチーム）"
added_date: "2026-11-25"
space_id: 10
---

# addyosmani/agent-skills — DEFINEからSHIPまで、ライフサイクル全体を覆う本番級スキル26種

## 概要

Googleの Addy Osmani による本番級エンジニアリングスキル集（Stars約12万、2026-11-25時点、MIT）。シニアエンジニアのワークフロー、品質ゲート、ベストプラクティスをスキルとして符号化し、DEFINE→PLAN→BUILD→VERIFY→REVIEW→SHIP の全フェーズを26スキル（＋メタスキル）で覆う。入口は10個のスラッシュコマンドで、各コマンドが適切なスキルを自動で有効化する。/build auto では計画承認後はタスク間を自律実行しつつ、各タスクのTDDと個別コミット、失敗時の停止は維持する。

## 要点

- 各スキルは手順・検証ゲート・「言い訳と反論」表まで含む構造化ワークフローとして書かれている
- Define側が厚い: interview-me（1問ずつ聞いて確信度95%まで要求を引き出す）、idea-refine、spec-driven-development、constraint-driven-development（品質基準を CONSTRAINTS.md に固定し、チェック回避を検出）
- Verify/Review側: TDD（テストピラミッド80/15/5）、doubt-driven-development（新規コンテキストでの敵対的レビュー）、code-review の5軸レビュー
- 導入は skills CLI（npx skills add）で70以上のエージェントに対応するほか、Claude Code/Codex等のネイティブプラグイン経路もある

## リファレンス

- [リポジトリ](https://github.com/addyosmani/agent-skills)

## 元情報

- https://github.com/addyosmani/agent-skills
