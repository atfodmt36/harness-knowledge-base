---
title: "heydamir/unslop — AI生成UIのSlopを検出して直すスキル"
url: "https://github.com/heydamir/unslop"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["AI Slop", "UI", "スキル", "Claude Code", "Codex", "Stars約3.2万"]
source: "auto"
source_name: "GitHub / heydamir"
added_date: "2026-12-20"
space_id: 212
---

# heydamir/unslop — AI生成UIのSlopを検出して直すスキル

## 概要

「AIが作ったように見えるUI」を、個性のある設計された画面へ直すClaude Code／Codex／Google Antigravity向けスキル（Stars約3.2万、2026-12-20時点、CC BY 4.0）。紫グラデーション、グロー、絵文字ラベル、大声のコピー、間隔のばらつきといったAI Slopの兆候をまず監査で洗い出し、プロダクトから引き出した方向性を定めてから、デザイナーの赤入れのようにパス単位で修正する。Next.js、React、Vue、Svelte、Tailwind、素のHTML/CSSに対応し、ライブサイトのURLだけでも適用できる。AI Slop対策をUI領域で具体化したスキルである。

## 要点

- 手順はAudit（Slopの兆候と場所の一覧化）→Direction（世界観、色を担う瞬間、署名となる細部の決定）→Passes（間隔、色、アイコン、コピー、書体、レイアウト、細部、ビジュアル、動きの順に修正）
- 編集前に監査と方向性を提示するため、早い段階で人間が舵を取れる。既に良い画面には全面改修せず小さな改善提案に留める
- ヒーロー画像が必要な場合は画像生成サービスの利用を提案するが、有料生成のたびにプロンプトを示して確認を取る
- 画面が直っていく様子を10秒未満の正方形動画にするStory video機能があり、Playwrightとffmpegを使う
- Claude Codeではプラグインとして、Codexではskill-installer経由で導入できる

## リファレンス

- [リポジトリ（heydamir/unslop）](https://github.com/heydamir/unslop)

## 元情報

- https://github.com/heydamir/unslop
