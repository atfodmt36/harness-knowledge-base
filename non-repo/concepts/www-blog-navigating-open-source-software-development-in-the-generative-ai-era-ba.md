---
title: "【別枠・概念】LF Research調査「生成AI時代のOSS開発」— PRの約25%が AI Slop、レビュー負担が大規模プロジェクトに集中"
url: "https://www.linuxfoundation.org/blog/navigating-open-source-software-development-in-the-generative-ai-era-balancing-velocity-and-community-health"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "AI Slop", "実証データ", "コードレビュー", "認知負荷", "メンテナ疲弊", "Linux Foundation"]
source: "user"
source_name: "Linux Foundation Research（2026年10月公開、Red Hat等が支援）"
added_date: "2026-12-05"
space_id: 115
---

# 【別枠・概念】LF Research調査「生成AI時代のOSS開発」— PRの約25%が AI Slop、レビュー負担が大規模プロジェクトに集中

## 概要

Linux Foundation Research が2026年10月に公表した、生成AIがオープンソース開発に与える影響の調査報告（回答者234人、2026年4〜6月実施、誤差±6.41ポイント）。コード作成時間は平均52%短縮される一方、メンテナの見積もりでは流入する PR の約25%が低品質な AI 生成物（AI Slop）で、大規模プロジェクトでは31%に達する。貢献量の増加（59%、大規模では69%）に対してレビュー側の検証能力が追いつかず、大規模プロジェクトではメンテナの64%がレビュー時間の長期化を報告し、燃え尽きが最大の懸念になった。AI Slop を「生成側の高速化が検証側へコスト転嫁される現象」として測った実証データとして、GitClear や Faros の調査と並べて参照できる。

## 要点

- 数値の読み方に注意: 25% はメンテナの主観的見積もりの平均であり、PR の実測カウントではない。図のカテゴリ表記（low-quality and/or AI-generated）と本文の表現にずれがあることも二次報道で指摘されている
- 時間短縮はタスクで大きくばらつく: コード作成52%に対し提案の議論は19%。複雑なタスクでは21%が「AIを使うと余計に時間がかかる」と回答。節約した時間は技術的負債の返済（66%）、新機能（63%）、学習（58%）へ再投資され、総負荷は減らず配分が変わる
- ガバナンスの遅れ: AI貢献を正式に認めるポリシーを持つプロジェクトは35%のみ。既存ポリシーの76%は「提出前の機能テストと行単位レビューは貢献者本人の責任」とし、検証責任を生成側へ戻す方向
- 処方箋として報告が挙げるのは、低品質PRのフィルタ、スケールする検証システム、AIによるトリアージ・レビュー補助、明確なAIガバナンス。生成を速くするだけでは不十分で、入口側のハーネス設計が要るという示唆

## リファレンス

- [LF公式ブログ（調査の要約）](https://www.linuxfoundation.org/blog/navigating-open-source-software-development-in-the-generative-ai-era-balancing-velocity-and-community-health)
- [OpenSSF プレスリリース](https://openssf.org/press-release/2026/10/30/new-lf-research-survey-shows-generative-ai-cuts-open-source-coding-time-in-half-but-25-of-incoming-pull-requests-are-considered-ai-slop/)

## 元情報

- https://www.linuxfoundation.org/blog/navigating-open-source-software-development-in-the-generative-ai-era-balancing-velocity-and-community-health
