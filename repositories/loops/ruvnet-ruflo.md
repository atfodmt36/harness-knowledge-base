---
title: "ruvnet/ruflo（旧 Claude Flow）— スウォーム編成と自己学習メモリを持つメタハーネス"
url: "https://github.com/ruvnet/ruflo"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["Ruflo", "Claude Flow", "swarm", "メタハーネス", "AgentDB", "自己学習", "MCP", "Stars約8.2万"]
source: "user"
source_name: "GitHub / rUv（ruvnet）"
added_date: "2026-11-25"
space_id: 18
---

# ruvnet/ruflo（旧 Claude Flow）— スウォーム編成と自己学習メモリを持つメタハーネス

## 概要

Claude Code と Codex のためのエージェント・メタハーネス（Stars約8.2万、2026-11-25時点、MIT）。旧名 Claude Flow。複数エージェントのスウォーム（階層型・メッシュ型などのトポロジと合意形成）、適応メモリ（HNSW索引の AgentDB ベクトル検索）、自己学習（ReasoningBank、軌跡学習）、バックグラウンドワーカー、プラグインマーケットプレイスまでを含む大型基盤。init でエージェント、hooks、メモリ、MCPサーバをプロジェクトへ入れ、Mission Control コンソールで実行の監視や権限制御ができる。

## 要点

- 導入経路で面が大きく違う: プラグイン導入はコマンドと一部スキルのみ、CLI導入（npx ruflo init）で 98エージェント、60超のコマンド、30スキル、hooks、デーモンまで入る
- コンソールの権限モデルは read/write/manage/full × ask/auto で、ネットワーク・支出・破壊的操作は auto でも確認が要る
- MetaHarness 機能で自分のエージェント構成を出荷前に監査（準備度1-100、設定のセキュリティ走査、スナップショットによる回帰検出）できる
- 規模と主張が大きいプロジェクトなので、数値系の主張は同梱の監査・ベンチマークスクリプトで裏取りしてから使うのが前提

## リファレンス

- [リポジトリ](https://github.com/ruvnet/ruflo)

## 元情報

- https://github.com/ruvnet/ruflo
