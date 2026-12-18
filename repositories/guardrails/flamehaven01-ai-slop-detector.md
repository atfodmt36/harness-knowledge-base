---
title: "flamehaven01/AI-SLOP-Detector — 「警告が消えた＝直った」を証明で切り分ける決定論的AI Slop検出器"
url: "https://github.com/flamehaven01/AI-SLOP-Detector"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["AI Slop", "静的解析", "Lint", "CI/CD", "Claude Code", "MCP", "ガードレール", "Stars約136"]
source: "user"
source_name: "GitHub / flamehaven01"
added_date: "2026-12-18"
space_id: 201
---

# flamehaven01/AI-SLOP-Detector — 「警告が消えた＝直った」を証明で切り分ける決定論的AI Slop検出器

## 概要

AI生成コードにありがちな空の関数、実体のないドキュメント、握りつぶしたエラー、使われない入力などを検出するローカル完結の決定論的静的解析ツール（Stars約136、2026-12-18時点、MIT、リリース80件）。Python／JavaScript・TypeScript／Go／Rust向けに計57ルールを持ち、APIキー・モデルダウンロード・ネットワーク呼び出しなしで、ファイルごとに0〜100のスコアと、場所・ルール・修正案つきの指摘を返す。最大の特徴は、修正前にsnapshotを取り、修正後にproveで「本当に直ったか」を証明する仕組みで、警告の抑制や関数の削除でごまかした変化をHOLDとして切り分ける。

## 要点

- prove のレシートは REVIEWABLE（人がレビューする候補であって承認ではない）か HOLD（抑制コメント追加、対象シンボル削除、測定値の変更などの理由付き）のどちらかで、指摘が消えたこと自体を修正の証拠にしない
- エージェント向け作業指示（--format ai-md）は、走査したファイルのSHA-256に各項目を紐づけ、ファイルが変わっていれば項目を無効として再走査を求める。抑制やしきい値変更による回避も禁止事項として明記する
- 導入面は広い: CLI、VS Code拡張、CIゲート（--ci-mode hard）、pre-commit、MCPサーバ、Claude Codeスキルとして使える
- hollow-code review（成功と見せて実効がない、失敗を成功と報告する等）はスコアには入れず、人のレビュー候補として分けて出す
- 同じ入力にはバイト単位で同一のJSONを返す決定論性を掲げ、主張の検証手順（CLAIM_VERIFICATION）もリポジトリに同梱する

## リファレンス

- [リポジトリ（flamehaven01/AI-SLOP-Detector）](https://github.com/flamehaven01/AI-SLOP-Detector)

## 元情報

- https://github.com/flamehaven01/AI-SLOP-Detector
