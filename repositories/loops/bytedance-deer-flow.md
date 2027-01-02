---
title: "bytedance/deer-flow — ByteDanceの長時間SuperAgentハーネス（DeerFlow 2.0）"
url: "https://github.com/bytedance/deer-flow"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["エージェントハーネス", "長時間実行", "サブエージェント", "サンドボックス", "永続メモリ", "LangGraph", "スキル", "Stars約8.9万"]
source: "auto"
source_name: "GitHub / ByteDance"
added_date: "2027-01-02"
space_id: 298
---

# bytedance/deer-flow — ByteDanceの長時間SuperAgentハーネス（DeerFlow 2.0）

## 概要

ByteDanceのオープンソースSuperAgentハーネス「DeerFlow」（Stars約8.9万、Forks約1.3万、2027-01-02時点、MIT、Python＋Node.js）。Deep Researchフレームワークとして始まったが、利用者がデータパイプラインやダッシュボード生成、コンテンツ自動化へ広げた実態を受け、2.0で基盤から書き直して「数分から数時間級のタスクを扱うハーネス」と再定義した。LangGraph／LangChain上に、ファイルシステム、メモリ、拡張可能なSkills、サンドボックス対応の実行、計画とサブエージェント生成を同梱し、セッション目標、コンテキスト圧縮、todoカウンタ、証拠ベースの意思決定、スケジュール実行、IMチャネル連携、GitHub webhook駆動エージェント等のガイドが揃う。セキュリティ面では、コマンド実行とファイル読み書きを行う前提で、Gateway管理者＝ホスト上のコード実行権限と同等であること、ツール承認が既定で無効であることを明示し警告する運用を取る。長時間自律実行ハーネスの全体設計と、その危険の開示の仕方の両面で参考になる。

## 要点

- 再定義の経緯が示唆的：Deep Research専用から、利用実態（パイプライン、ダッシュボード、コンテンツ自動化）に合わせて「仕事を実際に終わらせるランタイム＝ハーネス」へ2.0で全面刷新
- 長時間実行の部品：計画、サブエージェント生成、セッション目標、コンテキスト圧縮、todoカウンタ、タスクノート、証拠ベースの意思決定、スケジュールタスク、チェックポイント履歴
- 実行基盤：サンドボックス対応のファイル／シェル実行（ローカル、Docker、boxd、veFaaS等のプロバイダ）、長期メモリ（OpenViking連携含む）、MCP、エージェントチーム拡張
- 危険の明示：管理者権限＝コード実行権限、ツール承認は既定で無効（起動時に警告）など、サーバー公開前に読むべきSecurity NoticeをREADMEから直接案内

## リファレンス

- [リポジトリ（bytedance/deer-flow）](https://github.com/bytedance/deer-flow)
- [公式サイト（deerflow.tech）](https://deerflow.tech)

## 元情報

- https://github.com/bytedance/deer-flow
