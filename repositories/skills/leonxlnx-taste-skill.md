---
title: "Leonxlnx/taste-skill — コーディングエージェントに「デザインの目」を与える反AIスロップ・スキル（Taste Skill）"
url: "https://github.com/Leonxlnx/taste-skill"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Agent Skills", "AI Slop", "デザイン", "フロントエンド", "ブラウザ検証", "Claude Code", "Codex", "Stars約13.6万"]
source: "auto"
source_name: "GitHub / Leonxlnx"
added_date: "2027-01-02"
space_id: 297
---

# Leonxlnx/taste-skill — コーディングエージェントに「デザインの目」を与える反AIスロップ・スキル（Taste Skill）

## 概要

コーディングエージェントの生成するWebデザインを「量産型のAIページ」にしないためのAgent Skills集（Stars約13.6万、Forks約9,300、2027-01-02時点、MIT）。中核の design-taste-frontend スキル（v2.6）は、ブリーフと素材を受け取り、レイアウト選択とコピーライティングを行ったうえで、生成結果をローカルブラウザで実際に開いて確認する検証工程までを含む。素材（画像・フォント・動画）を事前に検査する look.mjs、写真上でのタイトル配置を比較する layout.mjs 等の決定的な補助ツール群が同梱され、感覚的な「センス」を検査可能な手順に分解している点が特徴。文章だけの taste-copywriting スキルも分離提供される。Claude Code／Codexのプラグイン、Pi Agent、npx skills など複数経路で導入でき、著者は cinetic（登録済み）と同じ Leonxlnx。AI Slop対策をデザイン領域で「スキル＋ブラウザ検証＋素材検査ツール」に落とし込んだ大規模事例である。

## 要点

- 反スロップの手順化：ブリーフ＋素材→レイアウトとコピーの生成→ブラウザで実物確認、までを1スキルの工程にし、生成して終わりにしない
- 決定的な補助ツール：素材検査（look.mjs、画像／フォント／動画のプレビューとフォールバック検出）、タイトル配置の比較検討（layout.mjs）など、判断を目視比較に変える道具が同梱
- 配布形態が多様：コンパクトZIP（Node 22+とブラウザのみ、APIキー不要）、Claude Code／Codexプラグイン、npx skills、Pi Agent。フルキットにはClaude Stop hookも含む
- 文章面の分離：taste-copywriting はデザインなしでも使える独立スキルとして提供され、Webコピー・ナビゲーション・製品状態の文面を扱う

## リファレンス

- [リポジトリ（Leonxlnx/taste-skill）](https://github.com/Leonxlnx/taste-skill)
- [公式サイト（tasteskill.dev）](https://tasteskill.dev)

## 元情報

- https://github.com/Leonxlnx/taste-skill
