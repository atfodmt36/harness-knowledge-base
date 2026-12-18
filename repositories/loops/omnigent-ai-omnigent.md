---
title: "omnigent-ai/omnigent — 複数ハーネスを束ねるオープンソースのメタハーネス"
url: "https://github.com/omnigent-ai/omnigent"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["メタハーネス", "マルチエージェント", "ポリシー", "サンドボックス", "Claude Code", "Codex", "ガードレール", "Stars約1.2万"]
source: "user"
source_name: "GitHub / omnigent-ai"
added_date: "2026-12-18"
space_id: 198
---

# omnigent-ai/omnigent — 複数ハーネスを束ねるオープンソースのメタハーネス

## 概要

Claude Code、Codex、Cursor、OpenCode、Goose、Antigravity、GitHub Copilot、Devin、Kiro、Hermes、Pi、自作エージェント等を単一の編成レイヤーから束ねるオープンソースのメタハーネス（Stars約1.18万、2026-12-18時点、Apache-2.0、Python、ステータスはalpha）。ハーネスを書き直さずに入れ替え・組み合わせでき、ポリシーとサンドボックスで統制しながら、ターミナル・ブラウザ・スマートフォン・デスクトップアプリから同一セッションをリアルタイムに共有・協働できる。2026年6月公開でコミット約9,000件、リリース29件と開発速度が速い。

## 要点

- 共通編成レイヤー: 対応ハーネスを同一セッションで混成でき、あるエージェントに別のエージェントの作業をレビューさせるような分担ができる
- ガバナンス: ポリシーで危険操作前の承認待ち、支出上限、到達できるツールの制限をサーバ全体・エージェント単位・チャット単位に適用できる
- クラウドサンドボックス: Modal、Daytona、E2B、Kubernetes、Databricks等12種超の使い捨て実行環境でセッションを動かせる
- 内蔵の Polly は自分ではコードを書かない多エージェント編成役で、Debby はデバッグ役として同梱される
- 注意: alphaであり、統制側のソフトウェア自体のセキュリティアドバイザリも複数公開・修正されてきた経緯があるため、最新版追従が前提

## リファレンス

- [リポジトリ（omnigent-ai/omnigent）](https://github.com/omnigent-ai/omnigent)
- [公式サイト omnigent.ai](https://omnigent.ai)

## 元情報

- https://github.com/omnigent-ai/omnigent
