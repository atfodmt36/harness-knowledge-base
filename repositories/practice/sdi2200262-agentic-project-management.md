---
title: "sdi2200262/agentic-project-management — Spec/Planを正本にPlanner・Manager・Workerが分担するAPM"
url: "https://github.com/sdi2200262/agentic-project-management"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["仕様駆動開発", "マルチエージェント", "コンテキスト管理", "ハンドオフ", "Claude Code", "AGENTS.md", "Stars約2,500"]
source: "auto"
source_name: "GitHub / sdi2200262"
added_date: "2026-12-23"
space_id: 231
---

# sdi2200262/agentic-project-management — Spec/Planを正本にPlanner・Manager・Workerが分担するAPM

## 概要

AI支援ソフトウェア開発のための仕様駆動マルチエージェントフレームワーク「APM（Agentic Project Management）」（Stars約2,500、2026-12-23時点、MPL-2.0、コミット785件・リリース65件）。長い会話で起きるコンテキストの劣化（context decay）と圧迫に対し、プロジェクトの意図を計画ドキュメントに記録することと、作業を別会話のエージェント群へ分割することで対処する。Plannerが人間と対話してSpec（何を作るか）とPlan（どう作るか）を書き、Managerがサブエージェントや別会話のWorkerへ割り当て・レビュー・進捗記録を行い、Workerが担当領域を実装・検証して報告する。状態は会話を超えて残る共有ファイル（TrackerとファイルベースMemory）に置かれ、コンテキストが満杯になったらHandoffで新しい会話へ役割を引き継ぐ。Claude Codeと、AGENTS.md／.agents/skills/ を使うCodex・OpenCode・Antigravity等で動き、CLI（agentic-pm）の apm init で導入する。

## 要点

- 役割分担はPlanner（意図の確定とSpec/Plan作成）→Manager（割当・レビュー・進捗とSpec/Planの維持）→Worker（担当領域の実装・検証・報告）で、人間がMessage Busの交換を仲介して統制を保つ
- コンテキスト対策が設計の核：意図は計画ドキュメントに外部化し、状態はTrackerとファイルベースMemoryに置くため、会話が終わっても・コンテキストが溢れてもHandoffで新会話が続きから再開できる
- 人間の関与度は柔軟で、Managerにサブエージェントで自動化させる／Workerとの調整を人間が仲介する／自分で割当を受ける、を混ぜて途中で変更もできる（productive frictionとして権威と理解を保つ設計）
- 大きな変更には人間の合意が必要というゲートがあり、自律実行と統制のバランスを取る
- 導入は npm の agentic-pm CLI（apm init / update / archive 等）。テンプレートはフォーク等でカスタマイズでき、カスタムリポジトリからインストールする仕組みもある

## リファレンス

- [リポジトリ（sdi2200262/agentic-project-management）](https://github.com/sdi2200262/agentic-project-management)
- [公式ドキュメント（agentic-project-management.dev）](https://agentic-project-management.dev/)

## 元情報

- https://github.com/sdi2200262/agentic-project-management
