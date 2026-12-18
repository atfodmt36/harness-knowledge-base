---
title: "withastro/flue — Astroチーム製、プログラム可能なTypeScriptエージェントハーネス基盤"
url: "https://github.com/withastro/flue"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["Flue", "ハーネス", "TypeScript", "サンドボックス", "Astro", "Agent Skills", "GitHub Actions", "Stars約0.9万"]
source: "user"
source_name: "GitHub / Astro（withastro）"
added_date: "2026-12-15"
space_id: 176
---

# withastro/flue — Astroチーム製、プログラム可能なTypeScriptエージェントハーネス基盤

## 概要

Astroチームによる「サンドボックス・エージェント・フレームワーク」（Stars約8,700、2026-12-15時点、Apache-2.0）。SDKではなく、Claude CodeやCodexのような自律エージェントの構造（セッション、ツール、スキル、指示、ファイルシステム、安全なサンドボックス）をTypeScriptでプログラム可能にしたハーネスそのものを提供する。エージェントは関数として定義し、useModel / useSandbox / useSkill / useTool で必要な文脈と権限を合成する。Node.js、Cloudflare Workers、GitHub Actions、GitLab CI/CD等へデプロイでき、失敗・再起動をまたぐ耐久性やサブエージェント委任、可観測性（OpenTelemetry）も備える。

## 要点

- 設計思想は「Not another SDK」: モデルにセッション・ツール・スキル・サンドボックスを与える組み込みTypeScriptハーネスで、エージェント自体を関数として合成する
- サンドボックスは仮想・ローカル・リモートコンテナから選べ、エージェントが安全にファイル変更と実作業を行える
- Durability（失敗や再起動後も受理済み作業を回復）、Subagents（専門ロールへの委任）、Channels（Slack/GitHub等の検証済みイベント受信）を標準で備える
- パッケージ構成: @flue/runtime（ハーネス本体）、@flue/cli、@flue/sdk、@flue/opentelemetry、@flue/postgres（永続化）

## リファレンス

- [リポジトリ（withastro/flue）](https://github.com/withastro/flue)
- [公式サイト（flueframework.com）](https://flueframework.com)

## 元情報

- https://github.com/withastro/flue
