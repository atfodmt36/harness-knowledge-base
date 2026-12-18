---
title: "HsienW/gun-harness-engineering — 業務利用の観点で Harness と Runtime の責務境界を整理する知識ベース"
url: "https://github.com/HsienW/gun-harness-engineering"
category: "概念・基礎"
category_slug: "concepts"
frame: "repositories"
kind: "repo"
tags: ["gun-harness-engineering", "概念", "Harness", "Runtime", "マルチエージェント", "権限", "回復", "Stars約33"]
source: "user"
source_name: "GitHub / HsienW"
added_date: "2026-12-14"
space_id: 168
---

# HsienW/gun-harness-engineering — 業務利用の観点で Harness と Runtime の責務境界を整理する知識ベース

## 概要

実製品でAIエージェントをどう制約し、実行を運び、失敗から回復させるかを整理した知識ベース（Stars約33、2026-12-14時点、MIT、コミット325件）。論文起点のインフラ論ではなく業務利用に絞り、製品実践が Harness の責務と能力をどう定義するか、Harness と Runtime の境界をどこに引くかを主題にする。著者のカスタマーサービス製品 Chat Gun の実務と Claude Code の解析が素材で、単一エージェントとマルチエージェントの両方を、Harness／Runtime の2軸で読める構成になっている。

## 要点

- 4層モデル: Infra（モデル）、Harness（何を見せ、どの能力を使わせ、どう承認し、人がどう介入・追跡するか決める制御層）、Runtime（状態遷移、再試行、権限制御、Trace等の実行核）、Business（ドメイン）
- 問いの立て方が実務寄り: 入力・履歴・外部データが競合したとき誰が優先するか、外界を変える操作を誰が承認するか、ツール失敗を会話構造を壊さずどうモデルへ返すか、クラッシュ後にどの状態を安全に回復できるか
- Knowledge Base Map は Agent Harness／Agent Runtime／Multi-Agent Harness／Multi-Agent Runtime の4領域×基礎・文脈・能力・ガバナンス等の分類で構成される
- Engineering Markers で状態を4区分する: Observed（Claude Codeのコードで確認）、Integrated（公式実行経路に接続済み）、Module available（部品はあるが配線未完）、Planned（未実装の設計）。クラスやテストの存在をもって end-to-end の能力ありとしない、という線引きが明示されている
- Harness→Runtime の引き渡しフロー（入力正規化→文脈・規則・能力の組み立て→モデルとツールのループ→ポリシーや人の判断の要求→結果と証拠の提示）が責務境界として示される

## リファレンス

- [リポジトリ（HsienW/gun-harness-engineering）](https://github.com/HsienW/gun-harness-engineering)

## 元情報

- https://github.com/HsienW/gun-harness-engineering
