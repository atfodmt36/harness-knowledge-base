---
title: "Harness Engineeringとは？AIエージェントの実行環境を設計する考え方 | Moji"
url: "https://www.moji-inc.com/articles/harness-engineering-toha-ai-agent-execution-environment"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "ガードレール", "ループエンジニアリング", "コンテキストエンジニアリング"]
source: "auto"
source_name: "www.moji-inc.com"
added_date: "2026-12-26"
space_id: 246
---

# Harness Engineeringとは？AIエージェントの実行環境を設計する考え方 | Moji

## 概要

Harness Engineeringを、モデル自体やプロンプトではなく、AIエージェントが働く外側の実行環境を設計する考え方として解説する記事である。仕事の契約、コンテキストと状態、ツールと権限、ガイドと制約、センサーによる評価、承認・停止・ログを一つの実行系として扱い、期待どおりに動かない原因をシステム全体で見直す視点を示す。OpenAIのCodexやMartin Fowlerサイト掲載記事の整理を引き、ガイドとセンサーによる継続的な改善活動として位置づけている。導入では、戻しやすく人が確認できる業務から小さく始める進め方を勧めている。

## 要点

- 定義は未統一という前提で、ハーネスエンジニアリングをモデルの外側を継続的に設計・改善し、エージェントの能力を再現可能な成果へ変える活動として扱う。対策をプロンプトの長文化だけに寄せないことが要点
- プロンプト、コンテキスト、実行グラフを置き換える概念ではなく、それらを含んだ上位視点。ツール権限、実行環境、テスト、承認、停止条件、ログ、改善ループまで接続・制御・評価する
- 構成要素として仕事の契約（task contract）、コンテキストと状態、ツールと実行環境、ガイドと制約、センサーと評価などを挙げ、『何をしてよいか』『何を正解とするか』『失敗時にどう戻すか』を設計する
- OpenAIのCodexにおけるharnessはモデルとツールのループを実行しセッションを維持する層と説明される。Birgitta Böckeler氏の整理では、事前に進め方を示すガイドと結果を検査するセンサーを組み合わせる継続的活動とされる
- 不調時の点検観点は、必要な情報を渡せているか、ツールが必要最小限か、結果を機械的に検証できるか、重要操作の前に人へ止められるか、を一つの実行系として見直すこと
- 最初のPoCは完全自律を目指さず、失敗しても戻しやすく成果物を人が確認できる業務を選ぶ。公開済み社内規程の検索と根拠付き回答下書きは始めやすく、顧客メール送信とCRM更新は承認・権限設計が先に必要と対比される

## リファレンス

- [Harness Engineeringとは？AIエージェントの実行環境を設計する考え方 | Moji](https://www.moji-inc.com/articles/harness-engineering-toha-ai-agent-execution-environment)

## 元情報

- https://www.moji-inc.com/articles/harness-engineering-toha-ai-agent-execution-environment
