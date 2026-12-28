---
title: "Loop Engineering and Self-Improving Code: A Research Report"
url: "https://github.com/eobodoechine/loop-engineering/blob/HEAD/research/loop-engineering-self-improving-code.md"
category: "ループ・自律実行"
category_slug: "loops"
frame: "non-repo"
kind: "concept"
tags: ["ループエンジニアリング", "自己改善ループ", "ハーネス", "AI駆動開発", "ガードレール", "単体テスト"]
source: "auto"
source_name: "github.com"
added_date: "2026-12-28"
space_id: 261
---

# Loop Engineering and Self-Improving Code: A Research Report

## 概要

2026年6月17日に編纂された、反復ループがAIシステムを駆動する仕組みに関する調査レポートである。エージェントの制御ループから、自身のコードを書き換えるシステム、プロンプト最適化、後継モデルの訓練、自律的なソフトウェア修復までを、「生成器＋検証器＋フィードバック」という共通の枠組みで整理する。重みを変えるかどうかや検証器の種類によって4系統に分類し、検証器の設計が成果の信頼性と失敗様式を決めることを論じる。AI駆動開発におけるループエンジニアリングと検証設計の基礎資料として有用である。

## 要点

- 中核の枠組みは「生成器を検証器付きのループに入れる」こと。生成器が行動・プログラム・プロンプト・パッチ等を提案し、検証器がツール結果・単体テスト・ベンチマーク・報酬モデル・形式的証明等の ground truth で採点し、結果を次回提案へフィードバックする
- 対象を4系統に整理する: 環境を検証器とするエージェントループ（重み固定、単一タスク内改善）、評価器で足場コードやプロンプトを進化させる自己改善／コード進化、重み自体を変える訓練フィードバックループ、テストスイートや性能カウンタで検証する自己修復ソフトウェア
- 系統間の差は主に、何を提案するか、何を検証器とするか、重みを変えるか／周辺のコードとテキストだけを変えるかにある
- 最も信頼できる成果は検証器が安価・高速・ごまかしにくい場合に得られ、例としてゲームの勝敗、単体テスト、形式的正しさ＋クロックサイクルカウンタが挙げられる
- 全系統共通の失敗様式は、検証器が不完全なときにループが意図ではなく指標を最適化してしまうことであり、検証器設計がループの成否を左右する
- エージェントループの基本周期は、タスク受領→推論／計画→ツール呼び出し等の行動→結果観察→進捗評価→完了または停止条件まで反復であり、各ステップで環境から ground truth を得る点が要となる。ReActを雛形とし、Reflexionは重み更新なしに試行をまたぐ記憶を加え、Self-Refineは単一タスク・単一モデル内でループを回す

## リファレンス

- [Loop Engineering and Self-Improving Code: A Research Report (GitHub)](https://github.com/eobodoechine/loop-engineering/blob/HEAD/research/loop-engineering-self-improving-code.md)
- [Eobodoechine/loop-engineering リポジトリ](https://github.com/eobodoechine/loop-engineering)
- [Anthropic: Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)

## 元情報

- https://github.com/eobodoechine/loop-engineering/blob/HEAD/research/loop-engineering-self-improving-code.md
