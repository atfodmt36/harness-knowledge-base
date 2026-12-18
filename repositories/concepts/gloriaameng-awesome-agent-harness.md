---
title: "Gloriaameng/Awesome-Agent-Harness — LLMエージェントハーネス初の学術サーベイ公式リポジトリ"
url: "https://github.com/Gloriaameng/Awesome-Agent-Harness"
category: "概念・基礎"
category_slug: "concepts"
frame: "repositories"
kind: "repo"
tags: ["サーベイ", "学術論文", "ETCSLV", "カタログ", "概念", "ハーネスエンジニアリング", "評価", "Stars約461"]
source: "user"
source_name: "GitHub / Qianyu Meng et al.（サーベイ論文公式）"
added_date: "2026-12-10"
space_id: 143
---

# Gloriaameng/Awesome-Agent-Harness — LLMエージェントハーネス初の学術サーベイ公式リポジトリ

## 概要

LLMエージェントのハーネスに特化した初の体系的サーベイ論文（Meng et al., 2026）の公式リポジトリ（Stars約461、2026-12-10時点、CC-BY-4.0）。ハーネスを H=(E,T,C,S,L,V) の6構成要素（実行ループ、ツール登録、文脈管理、状態ストア、ライフサイクルフック、評価インターフェース）として形式定義し、34システムを同じ証拠コード付きマトリクスで比較、168件の参考文献と30件の評価エントリを整理する。論文の版の合間もリソース索引が更新され続ける「生きたカタログ」として機能し、後発の7層分類 ETCLOVG サーベイのプロジェクトページもここを指す。

## 要点

- 分析単位はモデル単体でなく model–harness–environment の構成。モデルを固定してもツール・文脈方針・状態・権限・ループを変えれば振る舞いが変わるため、ハーネスは実験変数として扱うべきだとする
- ETCSLV の6要素でアーキテクチャのカバー範囲を測る。ただしカバー範囲と製品の成熟度・品質は別の問いであり、混同しないと明記
- アンカー事例は Claude Code、Codex、DeepSeek Harness、OpenClaw の4つで、同深度で解剖されている
- 長時間エージェントでは最終成否だけでなく軌跡とライフサイクルイベント自体が研究対象になる。自己改善には保持タスクでの検証・版管理・安全とコストのゲート・巻き戻し可能性が要る
- 歴史系譜として1990年代のソフトウェアテストハーネス、RL環境、初期LLMエージェント枠組みから現在の常駐ランタイムまでを接続している

## リファレンス

- [リポジトリ](https://github.com/Gloriaameng/Awesome-Agent-Harness)
- [プロジェクトサイト（対話的概要）](https://gloriaameng.github.io/Awesome-Agent-Harness/)
- [プレプリント v3（Preprints.org）](https://www.preprints.org/manuscript/202604.0428/v3)

## 元情報

- https://github.com/Gloriaameng/Awesome-Agent-Harness
