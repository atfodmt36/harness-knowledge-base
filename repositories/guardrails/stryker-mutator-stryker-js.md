---
title: "stryker-mutator/stryker-js — mutation testing でテストの質を測る（Stryker）"
url: "https://github.com/stryker-mutator/stryker-js"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["mutation testing", "テストの質", "Stryker", "JavaScript", "TypeScript", "検証", "Stars約3,400"]
source: "user"
source_name: "GitHub / Stryker Mutator"
added_date: "2026-11-25"
space_id: 33
---

# stryker-mutator/stryker-js — mutation testing でテストの質を測る（Stryker）

## 概要

mutation testing（コードに意図的なバグ＝ミュータントを注入し、テストが検出できるかでテストの質を測る手法）の代表的実装 Stryker の JavaScript / TypeScript 版（Stars約3,400、2026-11-25時点、Apache-2.0）。AI駆動開発ではエージェントがテストも書くため、カバレッジではなく「壊したら落ちるか」でテストの妥当性を検証する仕組みが効く。pstack の実践でもこの検証が使われ、8通りの破壊に対して7通りを検出したという記録がある。同系列に C# 向けの Stryker.NET があり、デスクトップ側のテスト検証にも使える。

## 要点

- 考え方: ミュータントを生き残らせるテストは、通っていても守っていない。検出率（mutation score）がテストの質の指標になる
- エージェントへのフィードバックとして使える: 生き残ったミュータントを提示してテスト追加を指示する、というループが組める
- 導入は @stryker-mutator/core を入れて stryker run。対象は src/lib 配下を自動探索し、テストコマンドは npm test が既定
- 実行コストが高いので、CI の全量常時は重く、重要モジュールへの限定や夜間実行などの運用設計が要る

## リファレンス

- [リポジトリ（StrykerJS）](https://github.com/stryker-mutator/stryker-js)
- [Stryker 公式サイト](https://stryker-mutator.io)

## 元情報

- https://github.com/stryker-mutator/stryker-js
