---
title: "czlonkowski/n8n-mcp — AIアシスタントにn8nワークフローの構築・検証・テストを操作させるMCPサーバー"
url: "https://github.com/czlonkowski/n8n-mcp"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["MCP", "n8n", "ワークフロー自動化", "検証", "Claude Code", "Cursor", "Stars約2.3万"]
source: "auto"
source_name: "GitHub / czlonkowski"
added_date: "2026-12-31"
space_id: 283
---

# czlonkowski/n8n-mcp — AIアシスタントにn8nワークフローの構築・検証・テストを操作させるMCPサーバー

## 概要

ワークフロー自動化基盤n8nを、Claude、ChatGPT、Cursor等のAIアシスタントがMCP経由で操作できるようにするMCPサーバー（Stars約2.3万、Forks約3,700、2026-12-31時点、MIT、TypeScript製）。失敗した実行の読み取りとエラー分析、ワークフローの部分編集（変更前にスナップショットを保存し、差分確認とロールバックが可能）、ノード／ワークフロー全体の検証と自動修復、webhook等を通じたテスト実行、認証情報やデータテーブルの管理、セキュリティ監査までをツールとして提供する。4,213のn8nノードと2,352のテンプレートの知識を同梱し、エージェントが実在のノードを推測でなく知識に基づいて構成できる。読み取り専用デプロイで書き込み操作を無効化でき、本番ワークフローに対するガードレールも用意される。エージェントの外部実行基盤（自動化プラットフォーム）をMCPで接続する形態の代表例である。

## 要点

- 検証系ツールが厚い: validate_node / validate_workflow / n8n_validate_workflow が未知ノードや必須項目漏れ、接続・式の破損を報告し、n8n_autofix_workflow が典型的な問題を修復する
- 変更前のスナップショット保存（最大10版）と差分・ロールバックにより、エージェントによる本番ワークフロー編集のリスクを下げる。読み取り専用デプロイも可能
- 4,213ノード・2,352テンプレートの同梱知識で、エージェントがノード構成を推測ではなく実データに基づいて行える
- n8n公式の内蔵MCPサーバーとは別実装で、複数インスタンス対応、認証情報の作成・更新、自動修復や監査など内蔵版にない機能を担う

## リファレンス

- [リポジトリ（czlonkowski/n8n-mcp）](https://github.com/czlonkowski/n8n-mcp)
- [ホスト型サービス（n8n-mcp.com）](https://www.n8n-mcp.com)

## 元情報

- https://github.com/czlonkowski/n8n-mcp
