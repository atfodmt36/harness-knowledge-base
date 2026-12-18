---
title: "AI Harness Engineering入門：エージェントを包む実行層を契約として設計する"
url: "https://zenn.dev/suwash/articles/ai-harness-engineering_20260515"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Hooks", "ガードレール", "検証・ガードレール"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-02"
space_id: 91
---

# AI Harness Engineering入門：エージェントを包む実行層を契約として設計する

## 概要

本記事は、Zhong & Zhuによる2026年5月のarXiv preprint「AI Harness Engineering」を解説し、コーディングエージェントの成否をモデル性能単体ではなくmodel–harness–environment systemからの創発として捉え直す。ハーネスをプロンプトやエージェントフレームワークではなく、文脈・ツール・記憶・検証・権限などを媒介する実行層（runtime substrate）として定義し、その責務を契約として設計する枠組みを紹介する。具体的には11責務の形式化、H0–H3の成熟度ラダー、8種のトレースによる評価プロトコルが中核となる。一方で未査読であり実証も単一タスクに留まるため、一般化には注意が必要だと明記されている。

## 要点

- 形式モデル C_system = F(C_model, C_harness, C_environment, T) で、問いを「モデルがパッチを生成するか」から「model–harness–environment systemが検証可能で帰属可能かつ保守可能な変更を生むか」へ移す
- 11責務（task interface／context manager／tool registry／project memory／task state／observability layer／failure attribution／verification protocol／permission boundary／entropy auditor／intervention logger）を Runtime Contract／Failure Mode／Evidence Artifact の3列で形式化する
- 成熟度ラダーH0–H3は加法的継承：H0はタスク記述＋ファイルのみ、H1でtool registry、H2でproject memory／task state、H3でobservability／verificationとReproduce→Attribute→Fix→Verify→Reportサイクルを追加する
- trace-based評価では各episodeを action／tool／context／verification の各trace、failure-attribution log、intervention log、entropy audit、outcome record の8種のauditable episode packageに変換し、最終パッチだけでなく実行証跡で測る
- 実装との対応として Claude Code Hooks、OpenAI Codexのsandbox／approval、SWE-agent、Phoenix＋OpenInference などが併記され、現場のチェックリストとして転用できるとされる
- 限界の明記：2026-05-13投稿のarXiv preprintで未査読・被引用ゼロ（執筆時点）、実証は単一のcontrolled task（repoA-T1: Node.js login app）のみでpopulation-levelの数値は報告されていない

## リファレンス

- [AI Harness Engineering入門：エージェントを包む実行層を契約として設計する（Zenn）](https://zenn.dev/suwash/articles/ai-harness-engineering_20260515)
- [Zhong & Zhu (2026) AI Harness Engineering: A Runtime Substrate for Foundation-Model Software Agents, arXiv:2605.13357](https://arxiv.org/abs/2605.13357)

## 元情報

- https://zenn.dev/suwash/articles/ai-harness-engineering_20260515
