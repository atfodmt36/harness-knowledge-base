---
title: "revfactory/harness — ドメイン記述からエージェントチームとスキルを生成するメタスキル工場"
url: "https://github.com/revfactory/harness"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["revfactory/harness", "メタスキル", "エージェントチーム", "スキル生成", "Claude Code", "検証", "自己改善ループ", "Stars約0.9万"]
source: "user"
source_name: "GitHub / revfactory"
added_date: "2026-12-16"
space_id: 182
---

# revfactory/harness — ドメイン記述からエージェントチームとスキルを生成するメタスキル工場

## 概要

Claude Code向けのメタスキル「Harness」のリポジトリ（Stars約9,467、2026-12-16時点、Apache-2.0）。「このプロジェクトのハーネスを作って」という一文で、ドメイン記述から専門エージェントのチーム構成と、彼らが使うスキル一式を生成する。v2は現行のマルチエージェント実行環境に合わせて全面再構築され、実行モードの選択、検証の追跡可能性、モデル階層の自動選択、/harness:evolve による進化（自己改善）までを含む。ハーネスそのものを設計・生成する側の道具として参照価値が高い。

## 要点

- 生成フローは8段階: 既存ハーネスの監査→ドメイン分析→実行モードとチームアーキテクチャ設計→エージェント定義（.claude/agents/）→スキル生成（.claude/skills/）→編成とCLAUDE.mdポインタ→検証・テスト→/harness:evolveによる保守・進化
- チーム構成は6パターン（Pipeline、Fan-out/Fan-in、Expert Pool、Producer-Reviewer、Supervisor、Hierarchical Delegation）から選び、それぞれ最適な実行モードへ対応付ける
- 実行モードは3種: 決定的な流れにはWorkflow、継続相談にはIDで再開できる専門エージェント、独立タスクには一回限りの委任。フェーズごとに依存関係と利用可能ツールで選ぶ
- 検証は追跡可能に設計: 複数ソースの重複所見を統合し、各候補を一度だけ検証、入力不足・検査失敗・判定不能を分けて報告する。スキル有無のA/Bテスト（trigger evals、dry run）も可能
- モデル方針: v1の全エージェントopus固定を廃し、タスクの複雑さ・期間・自律度・遅延要件で fable/opus/sonnet の階層を選び、正当化できない一律固定を禁止する
- v1の実測（作者測定、SEタスク15件のA/B）: 構造化された事前構成で平均品質49.5→79.3（+60%）、勝率15/15、出力分散-32%。採用判断は自前のパイロットで裏取りすべき数値と明記されている

## リファレンス

- [リポジトリ（revfactory/harness）](https://github.com/revfactory/harness)

## 元情報

- https://github.com/revfactory/harness
