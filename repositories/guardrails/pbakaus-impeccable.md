---
title: "pbakaus/impeccable — デザインの AI Slop を決定論的ルールで検出するスキル＋hook＋CI"
url: "https://github.com/pbakaus/impeccable"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Impeccable", "AI Slop", "デザイン検証", "hooks", "CI/CD", "GitHub Actions", "決定論的検出", "Stars約12.2万"]
source: "user"
source_name: "GitHub / Paul Bakaus"
added_date: "2026-12-05"
space_id: 113
---

# pbakaus/impeccable — デザインの AI Slop を決定論的ルールで検出するスキル＋hook＋CI

## 概要

AIエージェントが量産する画一的なUI（紫グラデーション、カードの入れ子、灰色文字など、いわゆるデザイン版 AI Slop）を出荷前に捕まえるためのスキルと検出器（Stars約12.2万、2026-12-05時点、Apache-2.0）。中核は LLM を使わない決定論的な62ルールの slop detector で、エージェントの編集に hook で割り込んで所見を返す経路、CLI で CI（GitHub Actions／SARIF）に組み込む経路、Chrome拡張で実ページに重ねる経路の3つを持つ。あわせて critique（ヒューリスティクス採点）と audit（a11y・性能・テーマ・レスポンシブを P0〜P3 で報告）を含む24コマンドで、生成・批評・監査を分ける。

## 要点

- 検出の主経路は hook: エージェントがUIファイルを編集するたびにスキャンし、完了宣言の前に所見を返す。「覚えているときだけ実行」では slop は捕まらない、という設計判断が明示されている
- CI 経路は終了コードで意味を分ける: 2=所見あり、1=スキャン不能（失敗として扱い、クリーンな結果に見せない）。SARIF 出力で GitHub code scanning に載せ、PR で新規の所見だけを失敗にできる
- プロジェクト文脈は PRODUCT.md（誰のための何か）と DESIGN.md（既存の視覚体系）に外化し、全コマンドがそれを読む。文脈ファイルで「意図」を固定してから生成・レビューさせる型
- ignore の運用まで含む: ブランドフォント等の正当な例外は理由付きで登録し、効かなくなった ignore は --report-unused-ignores で検出して CI を落とす（免除の腐敗もガードレール対象）
- 導入は npx impeccable install で利用中のコーディングツールを検出してスキルと hook を入れる。Claude Code、Codex、Cursor、Copilot、Gemini CLI 等20種前後に対応

## リファレンス

- [リポジトリ](https://github.com/pbakaus/impeccable)
- [公式ドキュメント](https://impeccable.style/docs)

## 元情報

- https://github.com/pbakaus/impeccable
