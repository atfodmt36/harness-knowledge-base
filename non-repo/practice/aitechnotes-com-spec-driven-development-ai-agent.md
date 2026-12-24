---
title: "仕様駆動開発でAIエージェントを構築する——実践的な始め方 | AI Tech Notes"
url: "https://www.aitechnotes.com/spec-driven-development-ai-agent.html"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "concept"
tags: ["仕様駆動開発", "テスト駆動開発", "AI駆動開発", "Gherkin", "BDD"]
source: "auto"
source_name: "www.aitechnotes.com"
added_date: "2026-12-24"
space_id: 234
---

# 仕様駆動開発でAIエージェントを構築する——実践的な始め方 | AI Tech Notes

## 概要

仕様駆動開発（SDD）をAIエージェント開発に適用する方法を、概念の説明から実装手順まで解説した記事。ビジネス要件を実行可能な仕様として定義し、そこからテストと実装の骨組みを生成する点で、TDDやBDDを発展させた手法として位置付けている。具体的には、Gherkinで振る舞いを記述し、BDDフレームワークでテスト化し、その仕様をシステムプロンプトに組み込む3ステップをコード例付きで示す。他手法との比較や適用・非適用の場面、仕様作成の所要時間の目安にも触れている。

## 要点

- SDDはTDDとBDDを発展させた手法として位置付けられ、単なるテストケースではなくビジネス要件を実行可能な仕様として定義し、そこからテストと実装の骨組みを生成する
- ステップ1: Gherkinでエージェントの振る舞いをFeature／Scenarioとして記述する。ビジネスアナリストと開発者の双方が読める自然言語形式であることが利点とされる
- ステップ2: Pythonのpytest-bddやbehaveといったBDDフレームワークを使い、Gherkin仕様からテストコードを生成・実装する
- ステップ3: 定義した仕様を単なるドキュメントに留めず、エージェント自身のミッションとしてシステムプロンプトに組み込んで実装を進める
- 他手法との比較では、TDDはテストコード中心でビジネス要件の表現性が低い一方、SDDは実行可能な仕様から自動生成でき複雑なエージェント開発に適すると評価されている。適用すべき場面と使うべきでない場面も整理されている
- 記事のFAQでは、仕様作成はエージェント1つあたり10〜20シナリオで1〜2日が目安で、後続の実装・テストで30〜50%の時間削減が期待できると見積もる。動作確認環境はmacOS 14／Python 3.12／Claude API 2025-01／OpenAI API v1.3.5で、Python 3.9以上を推奨している

## リファレンス

- [仕様駆動開発でAIエージェントを構築する——実践的な始め方 | AI Tech Notes](https://www.aitechnotes.com/spec-driven-development-ai-agent.html)
- [Cucumber - Gherkin Reference](https://cucumber.io/docs/gherkin/reference/)
- [pytest-bdd 公式ドキュメント](https://pytest-bdd.readthedocs.io/en/stable/)
- [behave 公式ドキュメント](https://behave.readthedocs.io/en/latest/)

## 元情報

- https://www.aitechnotes.com/spec-driven-development-ai-agent.html
