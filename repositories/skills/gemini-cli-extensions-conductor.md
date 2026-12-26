---
title: "gemini-cli-extensions/conductor — Antigravity／Claude Code向け仕様駆動開発プラグイン"
url: "https://github.com/gemini-cli-extensions/conductor"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["仕様駆動開発", "Conductor", "Antigravity", "Claude Code", "コンテキスト管理", "TDD", "Stars約3,900"]
source: "auto"
source_name: "GitHub / gemini-cli-extensions"
added_date: "2026-12-26"
space_id: 249
---

# gemini-cli-extensions/conductor — Antigravity／Claude Code向け仕様駆動開発プラグイン

## 概要

GoogleのGemini CLI拡張組織が公開する、AIコーディングエージェント向けの仕様駆動開発プラグイン（Stars約3,900、Forks約310、2026-12-26時点、Apache-2.0）。AntigravityとClaude Codeに対応し、エージェントを「先に測ってからコードを書く」プロジェクトマネージャとして動かす厳密なプロトコルを提供する。作業は Context → Spec & Plan → Implement のライフサイクルで進み、製品情報・ガイドライン・技術スタック・ワークフローを conductor/ 配下の管理対象アーティファクトとして保持することで、リポジトリ自体をエージェント対話の単一の情報源にする。機能やバグ修正は track という単位で spec.md と plan.md を作ってから実装し、論理単位を理解する git-aware な revert や、計画とガイドラインに対する review コマンドまで備える。

## 要点

- セットアップで conductor/product.md、product-guidelines.md、tech-stack.md、workflow.md（TDDやコミット戦略を含む）、code_styleguides/、tracks.md を生成し、プロジェクト文脈を共有基盤化する
- track ごとに spec.md（要件）と plan.md（フェーズ／タスク／サブタスク）を作り、承認後に implement がチェックを付けながら進める。人間がループに残る設計
- review は完了作業をガイドラインと計画に対して監査し、テスト実行のうえ Review Fixes フェーズを plan.md に追加する。revert はコミットハッシュでなく track／フェーズ／タスクの論理単位で巻き戻す
- UXレイヤーがホスト環境に適応する: GUIモーダルが使えるIDEでは視覚ダイアログ、端末では番号付きテキストメニューに自動で切り替わる。コマンド群は skills/ の SKILL.md と rules/ で構成される

## リファレンス

- [リポジトリ（gemini-cli-extensions/conductor）](https://github.com/gemini-cli-extensions/conductor)

## 元情報

- https://github.com/gemini-cli-extensions/conductor
