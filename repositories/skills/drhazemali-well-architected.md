---
title: "DrHazemAli/well-architected — 143スキルと決定論的チェック・ガードレールを備えたアーキテクチャ枠組み"
url: "https://github.com/DrHazemAli/well-architected"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["スキル", "ガードレール", "決定論的チェック", "アーキテクチャ", "Hooks", "CLI", "Claude Code", "Stars約215"]
source: "auto"
source_name: "GitHub / DrHazemAli"
added_date: "2026-12-24"
space_id: 235
---

# DrHazemAli/well-architected — 143スキルと決定論的チェック・ガードレールを備えたアーキテクチャ枠組み

## 概要

AI支援ソフトウェア開発のための「完全なアーキテクチャ一式」をうたうリポジトリ（Stars約215、2026-12-24時点、MIT、2026-12-14公開と新しいが公開9日で200超のStarsを集めた）。オープンなAgent Skills仕様に沿った143スキル（14カテゴリ）を中心に、長文リファレンス57章、決定論的チェック（56スキルに63チェック）、共有ガードレールhooks、運用ツールと wa CLI を一体で提供する。スキルは Claude Code・OpenCode・Codex・GitHub Copilot・Cursor・Antigravity で動き、各スキルは決定・トレードオフ・失敗モード・チェックリストを明記する。タスクは skill-router が担当スキルへ振り分け、検証可能な判断はチェックで証明し、できないものはガードレールやレビュー質問で受ける、という「助言で終わらせずループを閉じる」設計が核にある。カバー範囲はシステム／エンタープライズアーキテクチャ、ドメイン設計、API、SaaS、セキュリティ・ゼロトラスト、信頼性・可観測性、ミッションクリティカル運用、Azure／Microsoft Foundryまで広い。

## 要点

- タスクは skill-router が担当スキルへルーティングし、スキルは決定・トレードオフ・失敗モード・チェックリストを示す。判断をテストできる場合は決定論的チェックで証明し、できない場合はガードレール／レビュー質問で受ける設計
- 143スキル（14カテゴリ）のうち56スキルが計63の決定論的チェックを同梱。加えて共有hooks 3本（秘密情報の遮断、破壊的コマンドの遮断、編集ファイルの整形）と Azure／内部リーク／計画ドリフト用hooksがある
- wa CLI がスキャフォールド（wa create）、スキルルーティング、チェック実行（wa check run）、検証付き計画（wa plan）、push前ゲート（wa gate check）、引き継ぎ・プロジェクトメモリ・監査までを担う
- 方法論の核は Hazem's Principles（object／contract／authority／scope／evidence／recovery）で、すべての境界にこの6問への回答を求める。汎用ベストプラクティス集ではなく、エージェントが実行できエンジニアがレビューできる形にすることを狙う
- Claude Codeではカテゴリ単位のプラグインとしても導入でき、guardrails／internal-leaks／plan-guard の各プラグインは設定ファイルが無ければ不活性というオプトイン設計

## リファレンス

- [リポジトリ（DrHazemAli/well-architected）](https://github.com/DrHazemAli/well-architected)
- [Agent Skills 仕様（agentskills.io）](https://agentskills.io)

## 元情報

- https://github.com/DrHazemAli/well-architected
