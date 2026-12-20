---
title: "pawelkiszczak/ai-skills — ハーネスの過剰な制約を監査するunhobble-harnessスキル集"
url: "https://github.com/pawelkiszczak/ai-skills"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["ハーネス監査", "unhobble", "ガードレール", "評価", "スキル", "Stars約8"]
source: "auto"
source_name: "GitHub / pawelkiszczak"
added_date: "2026-12-20"
space_id: 213
---

# pawelkiszczak/ai-skills — ハーネスの過剰な制約を監査するunhobble-harnessスキル集

## 概要

既存のAIエージェントハーネスを監査し、0〜10で採点して「過剰な制約（hobbling）」を取り除くスキル集（Stars約8、2026-12-20時点、Apache-2.0、2026-12-09公開）。中心のunhobble-harnessは、旧モデル向けに積み上がったルール・批評役・ラッパー・ターン上限が現行モデルではコストと遅延だけを増やすという問題意識（Lance MartinのUnhobbling agent harnesses、2026-12-08）に基づく。依存ゼロの静的スキャナが7つの監査次元でpath:line付きの根拠を出し、決定的なガードレールとセキュリティ境界はモデル階層に合わせて残す。もう1つのidea-to-agentはアイデアから本番運用までの5フェーズ13ステップのプレイブックである。

## 要点

- 7つの監査次元: 検証とレビュー、努力と推論、プロセス誘導、ツール設計、マルチエージェント調整、リソースと時間のシグナル、フィードバックと評価ループ
- scan_harness.pyはPython標準ライブラリのみで動作し、AST／import解析でPydantic AI、LangGraph、OpenAI Agents SDK、Claude Agent SDK、Vercel AI SDK、Google ADKを自動判定して専用オーバーレイを読み込む
- 採点は決定的な基準を土台にAIの調整を±2.0に制限するhybrid方式が既定で、次元が4.0未満なら全体評価に上限をかけるボトルネック規則により平均でのごまかしを防ぐ
- 削除は評価ゲート付きで行い、git log -Sで来歴をたどって本番の傷跡（事故対応）と初期テンプレートを区別し、未カバーの事故パッチは先に回帰テスト化する
- CIゲートとして基準スコアを下回ると終了コード2で落とす使い方もでき、監査結果は対話型HTMLスコアカードにも出力できる

## リファレンス

- [リポジトリ（pawelkiszczak/ai-skills）](https://github.com/pawelkiszczak/ai-skills)

## 元情報

- https://github.com/pawelkiszczak/ai-skills
