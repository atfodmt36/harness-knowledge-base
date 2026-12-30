---
title: "ccch1mneyyy/dsh-Go — DeepSeek Harness等のエージェントをスマートフォンで動かしPCを遠隔操作するモバイルクライアント"
url: "https://github.com/ccch1mneyyy/dsh-Go"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["モバイル", "Android", "iOS", "DeepSeek Harness", "Claude Code", "Codex", "リモート操作", "Stars約8.5万"]
source: "auto"
source_name: "GitHub / ccch1mneyyy"
added_date: "2026-12-30"
space_id: 275
---

# ccch1mneyyy/dsh-Go — DeepSeek Harness等のエージェントをスマートフォンで動かしPCを遠隔操作するモバイルクライアント

## 概要

DeepSeek HarnessをはじめClaude Code、Codex、Antigravity等のコーディングエージェントをポケットに入れるコミュニティ製クライアント（Stars約8.5万、Forks約3,500、2026-12-30時点、AGPL-3.0、Dart製）。Android／iOS／HarmonyOSでは端末上にハーネス本体（DSH 0.3.0-rc.2）を同梱してスマートフォン単体でエージェントを実行でき、Windows／macOS／Linuxデスクトップとは暗号化LANゲートウェイやSSHで接続してPC側のエージェントを遠隔操作する。実行中のセッションへの途中指示やキュー投入、承認待ちコマンドの一覧管理、座席ごとの権限を持つ共有タスクボード、プラグインマーケットとMCPサーバー管理（CodexやClaude Codeからのインポート対応）まで備える。スマートフォン自体の自動操作はAndroid Accessibility／Shizuku等で可能だが、パスワードや支払い等の機微な手順はデフォルトでブロックされる。エージェントの実行・承認の界面をモバイルへ拡張するハーネスのクライアント実装である。

## 要点

- ローカル実行とリモート操作の両対応: Android／iOS／HarmonyOSでは端末上でハーネスを実行し、デスクトップとはSSH・DSHarness Remote・暗号化LANゲートウェイで接続して遠隔操作できる
- 実行中セッションへの途中指示・メッセージのキュー投入、ネイティブUIと公式Web UIの同一セッション切替、音声入力・ライブ音声通話に対応
- 承認待ちコマンドを1つのキューに集約し、座席ごとの権限を持つ共有タスクボードで作業を分担できる。機微な操作（パスワード・支払い）はデフォルトでブロック
- プラグインマーケットとMCPサーバー管理を内蔵し、CodexやClaude Codeの設定からMCPをインポートできる。Feishu・WeCom・DingTalk・Notion・Linear連携もある
- 基盤はDeepSeek公式のdeepseek-ai/deepseek-harness（登録済み）。モデルリクエストは利用者が設定したプロバイダへ直接送られ、統計は匿名集計のみでオプトアウト可能

## リファレンス

- [リポジトリ（ccch1mneyyy/dsh-Go）](https://github.com/ccch1mneyyy/dsh-Go)
- [基盤リポジトリ（deepseek-ai/deepseek-harness）](https://github.com/deepseek-ai/deepseek-harness)

## 元情報

- https://github.com/ccch1mneyyy/dsh-Go
