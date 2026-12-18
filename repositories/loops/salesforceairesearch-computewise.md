---
title: "SalesforceAIResearch/computewise — GPU実験の無駄を削る実行ハーネスとベンチマーク"
url: "https://github.com/SalesforceAIResearch/computewise"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["ハーネスエンジニアリング", "ループ・自律実行", "Claude Code", "Codex", "コスト最適化", "ベンチマーク", "Stars 2"]
source: "user"
source_name: "GitHub / Salesforce AI Research"
added_date: "2026-12-03"
space_id: 99
---

# SalesforceAIResearch/computewise — GPU実験の無駄を削る実行ハーネスとベンチマーク

## 概要

Salesforce AI Researchが2026年12月1日に公開した、AIエージェントのGPU実験の無駄を測るベンチマークComputeWiseと、その対策であるプラグインgpu-harnessのリポジトリ（Apache-2.0、Stars 2、2026-12-03時点・公開直後）。公式ブログによれば、主要7モデルにAI研究者の実務（学習手法やデータ整形レシピの選定等）をGPUクラスタ付きで解かせると、丁寧なエンジニアの2倍超〜5倍のGPU時間を浪費していた。対策は計画の規律（優先順位と停止規則）と決定的な実行機械（キュー投入・パッキング・再現可能な実行）を組み合わせた実行ハーネスで、Claude系では無駄の約90%を削減し、小さいHaikuがハーネスなしのOpusに8課題中7課題で勝った。リポジトリ側の実測でも、参照スケジュール比の超過時間がClaude系で約90%減、Codex系でも48〜63%減とされる。「モデルより周囲の仕組み」というハーネス論を、コスト実測で裏付けた原典級の事例。

## 要点

- ハーネスは2層構成: 計画法（何を先に試し、どの証拠で止め・方向転換するかの停止規則を先に教える）と実行機械（ジョブのキュー投入・パッキング・実行を決定的に同じ手順で回す）。片方だけでは無駄は消えなかった
- 効果の実測: ハーネスなしでは参照スケジュールの1.44倍の時間が典型。Claude Haiku/Sonnet/Opusにハーネスを付けると26組中25組が改善し、超過時間の合計は約90%減。1.25倍以上かかっていた組は25組から3組へ
- コスト対効果: ハーネス実行のトークン代はHaikuで$0.17〜0.42、Opusでも$4.60〜14.89に対し、節約できたGPU時間は1.2〜57時間（H100換算$8〜394）。数ドルのトークンで数百ドルのGPUを救う設計
- 使い方: gpu-harnessはClaude CodeとCodexのプラグインとして導入し、エージェントは候補を最大4ブランチに分け、各ブランチに判定役のサブエージェントを置く。答えを決めるジョブを先に走らせ、候補が棄却されたらそのジョブを即止める
- 限界も明記: 実GPUではなくシミュレーション／模擬GPUでの検証段階。複数GPU・複数マシン・sbatch投入は未対応で、単一マシン・1ジョブ1GPUのスイープや評価表が適用範囲

## リファレンス

- [リポジトリ（GitHub）](https://github.com/SalesforceAIResearch/computewise)
- [Salesforce公式ブログ: The AI Bill You're Not Watching (ComputeWise)](https://www.salesforce.com/blog/computewise/?bc=OTH)

## 元情報

- https://github.com/SalesforceAIResearch/computewise
