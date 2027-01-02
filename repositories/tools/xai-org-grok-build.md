---
title: "xai-org/grok-build — SpaceXAI公式のコーディングエージェントハーネス／TUI（Grok Build）"
url: "https://github.com/xai-org/grok-build"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["エージェントハーネス", "Rust", "TUI", "ACP", "MCP", "Hooks", "公式", "Stars約2.9万"]
source: "auto"
source_name: "GitHub / xai-org (SpaceXAI)"
added_date: "2027-01-02"
space_id: 295
---

# xai-org/grok-build — SpaceXAI公式のコーディングエージェントハーネス／TUI（Grok Build）

## 概要

SpaceXAI（xAI）が公開する公式コーディングエージェント「Grok Build」のRustソースコード（Stars約2.9万、Forks約5,300、2027-01-02時点、Apache-2.0）。フルスクリーンのターミナルTUIとしてコードベース理解、ファイル編集、シェル実行、Web検索、長時間タスク管理を行い、対話利用のほかヘッドレスでのスクリプト／CI利用、Agent Client Protocol（ACP）経由のエディタ組み込みにも対応する。社内モノレポから定期的に同期される公開ツリーで、SOURCE_REVファイルに元のコミットSHAを記録する運用を取る。ユーザーガイドにはMCPサーバー、スキル、プラグイン、hooks、サンドボックス等のハーネス機能一式が収録されており、大手モデル事業者自身のハーネス実装をソースで読める資料になっている。外部コントリビューションは受け付けていない。

## 要点

- 公式ハーネスの実装公開：TUI（xai-grok-pager）、エージェントランタイム（xai-grok-shell）、ツール実装（xai-grok-tools）、ワークスペース／チェックポイント（xai-grok-workspace）とクレート分割が明示され、ハーネスの内部構造を追える
- 3つの実行形態：対話TUI、ヘッドレス（スクリプト／CI）、ACPによるエディタ組み込み。用途ごとに同じランタイムを使い回す設計
- ユーザーガイドにスキル・プラグイン・hooks・MCP・サンドボックスを収録し、公式ドキュメント（docs.x.ai/build）と対応する
- 公開運用の型：モノレポから定期同期しSOURCE_REVで版を特定可能にする。ツール実装の一部はopenai/codexやsst/opencodeからの移植で、その旨をTHIRD-PARTY-NOTICESに明記

## リファレンス

- [リポジトリ（xai-org/grok-build）](https://github.com/xai-org/grok-build)
- [公式ドキュメント（docs.x.ai/build）](https://docs.x.ai/build/overview)
- [Grok Build 紹介（x.ai/cli）](https://x.ai/cli)

## 元情報

- https://github.com/xai-org/grok-build
