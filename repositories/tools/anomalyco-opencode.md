---
title: "anomalyco/opencode — モデル非依存のオープンソース・コーディングエージェント本体"
url: "https://github.com/anomalyco/opencode"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["OpenCode", "ハーネス本体", "コーディングエージェント", "モデル非依存", "plan/build", "Stars約23.2万"]
source: "user"
source_name: "GitHub / anomalyco"
added_date: "2026-12-08"
space_id: 131
---

# anomalyco/opencode — モデル非依存のオープンソース・コーディングエージェント本体

## 概要

オープンソースのAIコーディングエージェント本体（Stars約23.2万、2026-12-08時点、MIT）。ターミナルUIを中心に、デスクトップアプリ（ベータ）も提供し、特定モデルに縛られないモデル非依存のハーネスとして Claude Code / Codex の対抗軸になっている。組み込みエージェントはフルアクセスの build と、編集を既定で拒否しBash実行前に許可を求める読み取り専用の plan の2つで、Tabキーで切り替える。複雑な検索・多段タスク向けの general サブエージェントも内蔵する。権限の切り分けをエージェント単位で設計している点がハーネス設計の参考になる。

## 要点

- build（フルアクセス）と plan（読み取り専用・編集拒否・Bashは許可制）の2エージェントをTabで切替。権限設計が最初から組み込まれている
- モデル非依存で、npm/Bun/Homebrew/Nixなど導入経路が広い。デスクトップアプリはWindows/macOS/Linux対応（ベータ）
- general サブエージェントを @general で呼び出し、複雑な検索や多段タスクを委譲できる
- リリースが非常に活発（Releases 900超）。追う場合は個別変更よりエージェント権限モデルや設定体系といった安定した概念で押さえるのがよい

## リファレンス

- [リポジトリ](https://github.com/anomalyco/opencode)
- [公式サイト・ドキュメント](https://opencode.ai)

## 元情報

- https://github.com/anomalyco/opencode
