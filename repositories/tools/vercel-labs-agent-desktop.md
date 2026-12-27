---
title: "vercel-labs/agent-desktop — OSアクセシビリティツリーでデスクトップアプリを操作するComputer Use CLI"
url: "https://github.com/vercel-labs/agent-desktop"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["Computer Use", "MCP", "Windows", "デスクトップアプリ", "アクセシビリティ", "検証", "Stars約2.96万"]
source: "auto"
source_name: "GitHub / vercel-labs"
added_date: "2026-12-27"
space_id: 255
---

# vercel-labs/agent-desktop — OSアクセシビリティツリーでデスクトップアプリを操作するComputer Use CLI

## 概要

Vercel Labsが公開する、AIエージェントにデスクトップアプリの操作を与えるCLI兼Cライブラリ（Stars約2.96万、Forks約2,200、2026-12-27時点、Apache-2.0、Rust製）。スクリーンショットやピクセルマッチングに頼らず、OSのアクセシビリティツリーをJSONスナップショットとして読み取り、操作可能な要素ごとにrefを付けて返す。エージェントはrefに対してクリックや入力を行い、再度スナップショットを取って結果を検証するobserve-act-verifyループを回す設計で、モデル自体は内蔵せずループは利用側のエージェントに置く。WindowsではUI Automation、macOSではAX API、LinuxではAT-SPIを使うため、Windowsデスクトップアプリを含むクロスプラットフォームのエージェント検証・運用に使える。

## 要点

- スクリーンショットではなくアクセシビリティツリーをJSONで返すため、要素の特定が安定し、操作後の再スナップショットで結果を機械的に検証できる
- 全コマンドをstdio経由のMCPツールとしても提供する（desktop_snapshot、desktop_click、desktop_session_start等）。--read-onlyで変更系コマンドを外した安全な構成も可能
- エージェント向けガイドをバイナリ同梱し、agent-desktop skills get desktop / platform でバージョン一致した手順・リトライ規則を取得できる。skills.sh経由でハーネスへスキルとして導入可能
- コマンドは61種（実働57種）で、観察・ref操作・キーボード／マウス・アプリ／ウィンドウ管理・通知・クリップボード・待機・セッション・サンドボックスをカバーする。デフォルトはヘッドレスでフォーカスを奪わない

## リファレンス

- [リポジトリ（vercel-labs/agent-desktop）](https://github.com/vercel-labs/agent-desktop)

## 元情報

- https://github.com/vercel-labs/agent-desktop
