---
title: "bamboo-nova/meiseki — AIが書いた日本語を「明晰さ」だけに振って削る明晰化スキル"
url: "https://github.com/bamboo-nova/meiseki"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["日本語", "可読性", "Agent Skills", "textlint", "Hooks", "Claude Code", "Codex", "Stars約54"]
source: "user"
source_name: "GitHub / bamboo-nova"
added_date: "2026-12-18"
space_id: 200
---

# bamboo-nova/meiseki — AIが書いた日本語を「明晰さ」だけに振って削る明晰化スキル

## 概要

AIが書いた日本語ドキュメントから読解負荷の高い構文を削ぎ落とし、一読で理解できる本文に書き直すAgent Skill／プラグイン（Stars約54、2026-12-18時点、MIT、リリース15件）。狙いは「自然さ」やAI検出回避ではなく明晰さ（内容を知らない読者が一度読んで正しく理解できること）だけに置く。検出と採点はtextlintの決定論層、リライトはLLM層という分担で、二重否定や「の」の連鎖、過剰な名詞化、LLM定型句などを対象にする。Claude CodeとCodex CLIの両方のプラグイン形式に対応する。

## 要点

- 読解負荷スコア（RLS）: textlint指摘をカテゴリ別に重みづけして文数で正規化し、受け入れ基準は after < before を必須、二重否定は原則0件
- 意味の検算（v0.11.0〜）: 書き換え前後で数値・識別子・否定・条件・確度などの「印」を機械的に数えて比べ、意味が変わった恐れのある段落は1回だけ直し、直らなければ原文に戻すガードレールを持つ。架空文での検証データも同梱
- 任意の高速判定層 Jev（v0.9.0〜）: 文脈判断だけを型付き判定モデルに束ねて投げ、確信の強い判定だけ採用する。キー未設定なら従来の二層構成とまったく同じに動く
- 自動適用hookを同梱し、プラグイン利用時に検査を自動で回せる。Codex側のフックは初回の明示的な信頼付与（/hooks）が必要という運用注意もREADMEに明記
- 同梱スキルは他に、やさしい日本語化（yorisoi、出入国在留管理庁ガイドライン準拠）、理解度クイズ生成（rikai）、日本語MarkdownのPDF変換（jp-pdf）

## リファレンス

- [リポジトリ（bamboo-nova/meiseki）](https://github.com/bamboo-nova/meiseki)

## 元情報

- https://github.com/bamboo-nova/meiseki
