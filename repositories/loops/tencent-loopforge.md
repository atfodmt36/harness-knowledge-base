---
title: "Tencent/LoopForge — LOOP（SOP）でコーディングエージェントの納品を再現可能にする自己ホスト基盤"
url: "https://github.com/Tencent/LoopForge"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["Tencent公式", "LoopForge", "ループエンジニアリング", "SOP", "承認ゲート", "マルチエージェント", "自己ホスト", "Stars約6,100"]
source: "user"
source_name: "GitHub / Tencent 公式"
added_date: "2026-11-28"
space_id: 69
---

# Tencent/LoopForge — LOOP（SOP）でコーディングエージェントの納品を再現可能にする自己ホスト基盤

## 概要

Tencent公式の自己ホスト型コーディングエージェント納品基盤（Stars約6,100、2026-11-28時点、MIT）。Claude Code、Codex、CodeBuddy 等10種のエージェントCLIを置き換えるのではなく、その周りに役割・Dockerサンドボックス・工程・履歴・人間の承認ゲートを足す。チャットで試した進め方が有効と分かれば、Agent／Script／Human-gate／sub-LOOP のノード列である LOOP（SOP）として保存し、以降の要件を同じ工程で再現する。2026年11月に GitHub Trending 上位に入り、v0.4.0（11月17日）など週次ペースでリリースが続く。

## 要点

- 2つの進め方: Main Bot とのチャット（Dockerサンドボックスで探索的に進め PR を出す）と、保存済み LOOP の実行（固定工程＋承認で再現する）
- 役割分離: 計画・実装・レビュー・テストがそれぞれ独自のプロンプト、実行CLI、モデル、ルール、Skills、MCP を持つ
- Human on the loop: 承認ゲートで停止し、差し戻し先の工程を指定できる。一時停止・再試行・任意ノードからの再実行も可能で、実行履歴と成果物が残る
- 自己ホスト: Docker Compose で自前基盤に置き、要件単位でトークン／コスト集計も行う。ただし既定ではサインアップ有効・全インターフェース待ち受けのため、公開前にアクセスモデル確認が必須
- LoopForge Local（npx loopforge-cli）でサーバなしに Claude Code 等の中でワークフローを回す形態もある

## リファレンス

- [リポジトリ](https://github.com/Tencent/LoopForge)
- [解説: Tencent LoopForge（dev.to）](https://dev.to/sh20raj/tencent-loopforge-turn-coding-agents-into-repeatable-software-delivery-1oo2)

## 元情報

- https://github.com/Tencent/LoopForge
