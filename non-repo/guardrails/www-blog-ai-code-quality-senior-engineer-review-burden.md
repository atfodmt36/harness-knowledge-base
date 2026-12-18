---
title: "AI生成コードはコードレビュー負担を増やす — 「senior engineer tax」の実測（Faros）"
url: "https://www.faros.ai/blog/ai-code-quality-senior-engineer-review-burden"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "concept"
tags: ["AI Slop", "認知負荷", "コードレビュー", "レビュー負担", "senior engineer tax", "コンテキストエンジニアリング"]
source: "user"
source_name: "Faros AI ブログ（AI Engineering Report 2026 のテレメトリ）"
added_date: "2026-11-25"
space_id: 40
---

# AI生成コードはコードレビュー負担を増やす — 「senior engineer tax」の実測（Faros）

## 概要

Faros のテレメトリ（AI Engineering Report 2026）に基づき、AI生成コードがレビュー側の認知負荷をどう増やすかを実測で示した分析。AI導入度が高い組織では PR が51%大型化し、PRあたりのバグが54%増え、レビュー滞在時間の中央値は441%増、無レビューでマージされるPRが31%増えた。AIコードは慣用的で整って見えるため「有能そうに見える形で失敗」し（要件の誤読、もっともらしいが間違った境界条件）、レビュアーは構文チェックではなく意図の再構築という重い認知作業を強いられる。その負荷がシニアエンジニアに集中する状態を「senior engineer tax」と呼ぶ。対策はレビュー側の増強ではなく上流にあり、生成前にリポジトリの文脈を与えるコンテキストエンジニアリングと、人間に届く前に誤りを捕まえる検証ループ・ガードレール（ハーネスエンジニアリング）だとする。

## 要点

- 実測（AI導入度が高い組織）: PRサイズ+51.3%、PRあたり編集ファイル数+59.7%、PRあたりバグ+54%、初回レビューまでの中央値+156.6%、レビュー滞在時間は平均+199.6%・中央値+441.5%、無レビューマージ+31.3%
- AIコードの難しさは「能力がありそうに見える失敗」: 人間の下手なコードは雑さが注意を引くが、AIコードはその信号を消すため、レビュアーは『このコードは解くべき問題を本当に解いているか』という意図再構築の認知モードが必要になる
- AIがAIをレビューしても負荷は減っていない: PRの25%がAIエージェントにレビューされるようになった（2025年は0%）が、レビューコメント数は+25%・長さは+22.7%で、人間の負担は増えた
- 文脈の効果は対照実験で確認: リポジトリ固有の文脈なしでは最良モデルでも正確性スコアが負になり得るが、文脈を与えると旧世代モデルでも正に転じ、最良モデル＋文脈が最上位。モデル選択より文脈とハーネスへの投資が効く
- CodeRabbit の分析（実OSSのPR 470件）では、AI生成コードは人間より1.7倍多くの問題を出し、ロジック・正確性エラーは75%増、アルゴリズムエラーは2倍超

## リファレンス

- [原典（Faros ブログ記事）](https://www.faros.ai/blog/ai-code-quality-senior-engineer-review-burden)
- [関連: AI Slop 問題の深刻化と対策（Zenn）](https://zenn.dev/proyuki02/articles/1f1f79261fdc04)

## 元情報

- https://www.faros.ai/blog/ai-code-quality-senior-engineer-review-burden
