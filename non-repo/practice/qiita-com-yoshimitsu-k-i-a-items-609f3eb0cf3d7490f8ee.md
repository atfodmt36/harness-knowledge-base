---
title: "AI駆動開発ハーネス「Crucible」の実用事例 ― ゲーム開発726タスクの実測"
url: "https://qiita.com/yoshimitsu-k-i-a/items/609f3eb0cf3d7490f8ee"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "Crucible", "実測データ", "検証工程", "コスト計測", "認知負荷", "AI駆動開発"]
source: "auto"
source_name: "Qiita / yoshimitsu-k-i-a"
added_date: "2026-12-21"
space_id: 219
---

# AI駆動開発ハーネス「Crucible」の実用事例 ― ゲーム開発726タスクの実測

## 概要

独自のAI駆動開発ハーネスCrucible（Contract-First設計、公開リポジトリなし）を、Godotによるゲーム開発プロジェクトへ30日間（実稼働28日）適用した実測報告。完了726タスク・廃棄27件（3.6%）、累積変更112万行、API換算91万9,101円（サブスクリプション枠内で追加課金0円）。前編のCrucible自身の開発（269タスク）と合わせ約1か月で995タスク・API換算105万円分を処理した。著者は有効性の証明ではなく観測結果の報告だと明記し、週次メトリクス、手戻り内訳、検証工程の内訳まで数値で開示している。

## 要点

- 完了タスク単価は第2週の2,076円から第4週907円へ改善し、第4週は廃棄0件。ただしタスク粒度は不統一で、追加行あたりコストは第1週より高いなど、全側面が改善したわけではないと留保している
- ボトルネックはAIから検証へ移った: 第4週はVerify時間がAI実行時間に匹敵し、12月18日は合計の62.2%がVerify。上位3テストスイートでVerify時間の88.4%を占め、『fast』と名の付くスイートが実行頻度ゆえに最大の消費源だった
- コストの46%は実装ではなく相談・設計・現状分析（CONSULT）。同じ全体像分析をAIに繰り返させる無駄が大きく、被開発物の全体像を永続管理するSystem Model（Capability/Architecture/依存/設計判断/不変条件/トレーサビリティ）の構想につながった
- 手戻りコストは総額の13.4%で、その66.9%が中断・再開由来。対策はタスクの事前分割、適応型タイムアウト、Context Pack復元、行き詰まり検知とPivot、セマンティックな状態引き継ぎ
- AI生成テストへの警告: 実装をなぞるミラーテストや過剰モックは実行しても品質保証にならない。決定論的に検証すべきものはテスト、意味的充足や視覚品質はAI評価と、性質で使い分けるTest Discipline／Semantic Contractを導入した

## リファレンス

- [原典（Qiita: ゲーム開発726タスク実用事例）](https://qiita.com/yoshimitsu-k-i-a/items/609f3eb0cf3d7490f8ee)
- [前編（Qiita: Crucibleを32日間自己進化させた実測）](https://qiita.com/yoshimitsu-k-i-a/items/3713844915d41c3dcb30)

## 元情報

- https://qiita.com/yoshimitsu-k-i-a/items/609f3eb0cf3d7490f8ee
