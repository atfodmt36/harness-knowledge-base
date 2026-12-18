---
title: "getsentry/MobileBuildMCP（旧 XcodeBuildMCP）— iOS/macOS開発をエージェントに開く MCP＋CLI"
url: "https://github.com/getsentry/XcodeBuildMCP"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["iOS", "macOS", "モバイル", "MCP", "Xcode", "xcodebuild", "Sentry", "Stars約6,600"]
source: "user"
source_name: "GitHub / Sentry"
added_date: "2026-11-25"
space_id: 29
---

# getsentry/MobileBuildMCP（旧 XcodeBuildMCP）— iOS/macOS開発をエージェントに開く MCP＋CLI

## 概要

Sentry製の、iOS・macOS プロジェクト向け MCP サーバ兼 CLI（Stars約6,600、2026-11-25時点、MIT）。旧名 XcodeBuildMCP から MobileBuildMCP に改名された。エージェントが xcodebuild を直接叩く代わりに、ビルド、テスト、シミュレータ操作、ログ取得などを構造化されたツールとして提供し、Claude Code、Codex、Cursor 等の MCP クライアントから使える。モバイル開発はビルドや署名やシミュレータ管理が煩雑で、エージェント化の障壁を下げる層として代表的な存在。

## 要点

- MCPサーバと CLI の両形態を1パッケージで提供（brew / npm）。CLI はターミナルから直接、MCP はエージェント経由で同じ道具を使える
- エージェント向けスキル（MCP Skill / CLI Skill）も同梱し、ツールの使い方自体をエージェントに学習させる構成
- 要件は macOS 14.5以降、Xcode 16以降。実機向けツールはコード署名の設定が前提
- プライバシー開示あり: Sentry によるランタイムエラーのテレメトリのみで、オプトアウト方法が明記されている

## リファレンス

- [リポジトリ（現 MobileBuildMCP）](https://github.com/getsentry/XcodeBuildMCP)
- [公式ドキュメント](https://xcodebuildmcp.com)

## 元情報

- https://github.com/getsentry/XcodeBuildMCP
