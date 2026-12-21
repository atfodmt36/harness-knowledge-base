---
title: "synthesisengineering/synthesis-skills — 75スキルと4つのライフサイクルhooksを持つマルチハーネス用プラグイン"
url: "https://github.com/synthesisengineering/synthesis-skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Synthesis Skills", "Agent Skills", "Hooks", "ガードレール", "マルチハーネス", "Claude Code", "Codex", "Stars約29"]
source: "auto"
source_name: "GitHub / synthesisengineering"
added_date: "2026-12-21"
space_id: 217
---

# synthesisengineering/synthesis-skills — 75スキルと4つのライフサイクルhooksを持つマルチハーネス用プラグイン

## 概要

Agent Skillsオープン標準に沿った再利用可能なスキル集を、Claude Code・Codex・GitHub Copilot向けの単一プラグインとして配布するリポジトリ（Stars約29、2026-12-21時点、Apache-2.0、リリース117件）。ソフトウェア工学・執筆・プロジェクト管理など75スキルに加え、小さなランタイム（synthesisコマンドと4つのライフサイクルhooks）を持つ。Version 5でランタイムを要件から作り直し、全スキルを単一形式に書き直した。方法論スキルは指示のみでどのクライアントでも使え、セッション調整やガードが必要なスキルはランタイムが担う。

## 要点

- 4つのhooksがすべて ~/.synthesis/v5/bin/synthesis-hook を呼ぶ固定パス方式で、プラグインフォルダの削除で稼働中セッションが壊れない。SessionStartはプロジェクトの PRIME-DIRECTIVE.md と CONTEXT.md の現況を注入し、コンパクション後にも自動で復帰する
- PreToolUseガードが fail-closed: 送信・デプロイ・破壊的コマンド（rm -rf、mainへのforce push等）を検査し、設定が読めない場合は通さず止める。送信とデプロイは本人が自分のメッセージで approve <code> と打つ一回限り・15分有効の承認が要る
- 各スキルは SKILL.md を8,000バイト以内に収め、目的・拘束ルール・目次（各参照ファイルをいつ読むか）・手順の形式に統一。長い資料は参照ファイルへ逃がし、どのハーネスでも全文が読まれる設計
- 並行セッション対策: synthesis claim で書込み対象を事前に占有し、他セッションの占有ファイルへのコミットをグローバルgitフックが止める。プロジェクト状態はgitに保持し、コンパクションやハーネス乗り換えを越えて継続できる
- tools/slop-detection などAI Slop検出の道具も同梱し、検証（Verification）の章でスキルの品質確認方法を定義している

## リファレンス

- [リポジトリ（synthesisengineering/synthesis-skills）](https://github.com/synthesisengineering/synthesis-skills)
- [Agent Skills 標準（agentskills.io）](https://agentskills.io)

## 元情報

- https://github.com/synthesisengineering/synthesis-skills
