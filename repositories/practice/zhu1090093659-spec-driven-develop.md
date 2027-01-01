---
title: "zhu1090093659/spec_driven_develop — アーキテクチャ先行の仕様駆動開発ワークフロー（適応制御つき）"
url: "https://github.com/zhu1090093659/spec_driven_develop"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["仕様駆動開発", "タスク分解", "GitHub Issues", "コードレビュー", "適応制御", "Claude Code", "Codex", "Stars約990"]
source: "auto"
source_name: "GitHub / zhu1090093659"
added_date: "2027-01-01"
space_id: 290
---

# zhu1090093659/spec_driven_develop — アーキテクチャ先行の仕様駆動開発ワークフロー（適応制御つき）

## 概要

大規模な変更を仕様駆動のループに変える、アーキテクチャ先行のワークフロープラグイン（Stars約990、Forks約100、2027-01-01時点、MIT、純Markdown＋補助スクリプト、SDKやランタイム依存なし）。中核スキル Spec-Driven Develop は意図把握→深い分析（S.U.P.E.R原則による健全性評価）→意図の精緻化→タスク分解→進捗追跡→確認と実行→アーカイブの7フェーズで進め、GitHubがあればタスクごとにIssue・マイルストーン・ラベルを自動生成し、フェーズ単位でレビュー可能なバッチPRにまとめる。v1.10で加わった適応制御は、実績工数や依存のずれから drift_score を累積し、閾値（20%／40%／60%）に応じて警告・再分解・スコープ再評価へ自動で切り替える閉ループである。構造化討論の Deep Discuss と、所見先行のコードレビュー Review SPD も同梱される。

## 要点

- 7フェーズのパイプラインとS.U.P.E.R原則（アーキテクチャ健全性評価）をタスク分解の駆動軸にし、各タスクへ設計ドライバを注記する
- 適応制御: タスクごとに実績テレメトリを集め drift_score を更新。20%で警告、40%で残タスク再分解、60%でスコープ再評価と、計画のずれへの応答が閾値で機械化されている
- GitHubネイティブ追跡: Issue／Milestone／Label／Projectsを自動生成し、統合はフェーズ単位のバッチPR（IssueごとのPRにしない）でレビュー範囲を保つ。ghが無ければローカル専用モードへ自動で縮退
- 実行はオーケストレータ中心が既定で、並行レーンはファイル集合が分離し独立検証できる場合のみ（最大4レーン）。レビューも機械検証→自己diff→独立レビュアーの段階制

## リファレンス

- [リポジトリ（zhu1090093659/spec_driven_develop）](https://github.com/zhu1090093659/spec_driven_develop)

## 元情報

- https://github.com/zhu1090093659/spec_driven_develop
