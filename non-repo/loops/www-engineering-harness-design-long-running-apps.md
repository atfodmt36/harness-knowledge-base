---
title: "【別枠・概念】長時間実行アプリのためのハーネス設計 — 生成と評価を分ける（Anthropic）"
url: "https://www.anthropic.com/engineering/harness-design-long-running-apps"
category: "ループ・自律実行"
category_slug: "loops"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "Anthropic公式", "長時間実行", "自己改善ループ", "AI Slop", "評価分離", "ループエンジニアリング"]
source: "user"
source_name: "Anthropic Engineering"
added_date: "2026-11-26"
space_id: 57
---

# 【別枠・概念】長時間実行アプリのためのハーネス設計 — 生成と評価を分ける（Anthropic）

## 概要

Anthropic公式ブログによる、長時間自律実行ハーネスの続編的な設計論。先行する長時間実行ハーネス（初期化エージェント＋1機能ずつ実装＋構造化成果物での引き継ぎ）の天井を破るため、GANの発想で生成エージェントと評価エージェントを分離した。自己評価は甘くなるという観測が起点で、主観的な品質も採点基準に落とし込めば外部評価者による反復改善が回ることを、フロントエンド設計の実験で示す。その知見をフルスタック開発へ拡張し、プランナー／ジェネレータ／エバリュエータの3エージェント構成、スプリント契約（着手前に完了条件を合意する仕組み）、Playwright MCPによる実利用ベースのQAまでを具体化している。AI Slop対策としての評価分離の原典としても読める。

## 要点

- 失敗モードは2つ: コンテキストが満ちるにつれて一貫性が崩れる（と、限界が近いと感じて早期に切り上げるcontext anxiety）、もう1つは自己評価の甘さ。後者は生成と評価の分離で対処する
- 主観的品質の扱い: 『良いデザインか』ではなく設計原則への適合として採点基準化し、デザイン品質と独創性を重く配点することで汎用的なAI Slopパターンを明示的に減点する。評価者はfew-shotの採点例で較正する
- 評価者は静止画ではなくPlaywright MCPで実ページを操作してから採点する。生成側は評価の傾向を見て洗練か方向転換かを各回判断し、5〜15回反復する
- フルスタック版は3エージェント: プランナー（短い指示を製品仕様へ拡張。細部を決めすぎると誤りが下流へ波及するため高水準に留める）、ジェネレータ（1機能ずつのスプリント実装）、エバリュエータ（実アプリを操作して基準採点し、閾値未満ならスプリント不合格として差し戻す）
- スプリント契約: 実装前に生成側が作るものと検証方法を提案し、評価側がレビューして合意してから着手する。エージェント間の通信はファイル経由
- モデル世代による設計変更も明記される: Opus 4.5ではcontext anxietyがほぼ消えたため、コンテキストリセットを外し自動コンパクションに任せる構成へ変えた。ハーネスはモデルの弱点に合わせて組み替えるものという姿勢が通底する

## リファレンス

- [原典（Anthropic Engineering）](https://www.anthropic.com/engineering/harness-design-long-running-apps)
- [先行記事: 長時間実行エージェントのための効果的なハーネス](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [関連: コンテキストエンジニアリング](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

## 元情報

- https://www.anthropic.com/engineering/harness-design-long-running-apps
