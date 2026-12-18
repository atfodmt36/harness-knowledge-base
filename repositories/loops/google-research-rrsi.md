---
title: "google-research/rrsi — ハーネス自体を正則化つきで再帰的に自己改善する Google Research の実装"
url: "https://github.com/google-research/rrsi"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["RRSI", "自己改善ループ", "ハーネスエンジニアリング", "Google Research", "過学習防止", "git worktree", "Terminal-Bench", "Stars約1,900"]
source: "user"
source_name: "GitHub / Google Research"
added_date: "2026-12-07"
space_id: 125
---

# google-research/rrsi — ハーネス自体を正則化つきで再帰的に自己改善する Google Research の実装

## 概要

モデルの重みを固定したまま、プロンプト・制御フロー・ツール・メモリ・文脈管理といったハーネス自体を再帰的に改善する手法 RRSI（Regularized Recursive Self-Improvement）の公式実装（Stars約1,900、2026-12-07時点、Apache-2.0）。固定の進化用タスク集合でハーネスを進化させると訓練タスクを暗記して分布外で gains が消える過学習が起きるため、編集空間は開いたまま探索の軌跡を正則化する。候補は git worktree で作られ、評価と採否の証拠が編集履歴として残る。Terminal-Bench 2.1 で 74.2→80.2、分布外の SWE-bench Verified でも 82.0→83.8 と、自己改善ループの過学習対策を実測で示した点が実務的にも示唆が大きい。

## 要点

- 提案側の正則化: 候補1件が束ねられる独立編集数に焼きなまし型の予算上限を設け、提案者を全編集履歴で条件づけて反証済みの仮説を再提案させず、停滞時は未使用コンポーネントへ探索を誘導する
- 選択側の正則化: 批評役が評価前に suite 固有ロジック（リーク）をふるい、ノイズ調整済みフロアで評価分散内の gains を弾き、追加の推論トークンは実測 gains で払うコスト規則を課し、効かなくなった部品は剪定する
- 候補ハーネスは evolve/<domain> ブランチからの git worktree で起草・審査・評価され、採用時は fast-forward で incumbent が常に1コミットとして残る。編集履歴には編集ごとにコンポーネント・仮説・スコアとコストの変化・ verdict が記録される
- 同じループが3ドメインで動く: コーディング（Terminal-Bench 2.1）、文書業務（Harvey LAB）、工学設計（EngDesign）。ドメイン追加は adapter 1モジュールの実装で済む設計
- 実測（凍結ポリシーは Claude Opus 4.8）: Terminal-Bench 2.1 は 74.2→80.2（+6.0）、分布外 SWE-bench Verified 82.0→83.8、JobBench 36.0→40.7、GDPval 48.8→52.3。Gemini 3.5 Flash をポリシーにしても Terminal-Bench 64.6→78.7 とモデル非依存性も示す
- 注意: Google の公式サポート製品ではない旨が明記されている研究コード。実行には Vertex AI 等の LLM 設定とベンチマーク側の環境構築が要る

## リファレンス

- [リポジトリ（google-research/rrsi）](https://github.com/google-research/rrsi)
- [論文 RRSI（arXiv:2609.24972）](https://arxiv.org/abs/2609.24972)
- [論文レビュー: RRSI: Regularized Recursive Self-Improvement of Agent Harnesses](https://baba9811.github.io/en/papers/0047-rrsi-regularized-recursive-self-improvement-of-agent-harness/)

## 元情報

- https://github.com/google-research/rrsi
