---
title: "SakanaAI/SakanaCode — ハーネス自体をオープンにしたSakana AI公式コーディングエージェント"
url: "https://github.com/SakanaAI/SakanaCode"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["Sakana AI", "ハーネス本体", "Rust", "Fugu Max v2", "自己改善ループ", "プラグイン", "Apache-2.0", "Stars約272"]
source: "user"
source_name: "GitHub / Sakana AI 公式"
added_date: "2026-12-18"
space_id: 199
---

# SakanaAI/SakanaCode — ハーネス自体をオープンにしたSakana AI公式コーディングエージェント

## 概要

Sakana AIが2026-12-15に公開した公式コーディングエージェントのオープンソース実装（Stars約272、2026-12-18時点、Apache-2.0）。フロントエンド非依存のRustコア（sakanacode-core：エージェントループ、セッション、モデルクライアント、ツール、サンドボックスポリシー、ミドルウェア、エンジンフック）とCLI、プラグインSDKを収める。制御ループ・ツールセット・ミドルウェア・UIをプラグインとして差し替え可能にし、ハーネス側を実行信号でモデルが改良し、モデル側がハーネスを拡張するという再帰的自己改善（RSI）のループを閉じる設計を公式発表で掲げる。既定モデルは編成モデル Fugu Max v2。

## 要点

- ハーネスの透明性: システムプロンプトは同梱ミドルウェア内のテンプレートとして実装され、設定画面から確認・書き換えができる。WebAssemblyで独自ミドルウェアを書いてハーネス内で実行することも可能
- サンドボックス: sakana doctor で強制可否を報告し、LinuxではLandlock（カーネル6.2+）、利用可能ならbubblewrapで追加保護する
- 対象はコードだけではない: ドキュメント、データセット、スプレッドシートも扱い、出典付きレポートやチャートを生成する用途を公式に掲げる
- 提供形態: macOS向けデスクトップアプリとmacOS・Linux向けCLI。CLIは公式インストーラまたは crates.io の sakanacode から導入する
- 注意: コアとCLIは実験的ソフトウェアと明記され、機能変更があり得る。モデル（Fugu Max v2）とホスト型APIはオープンではなく、利用はSakana API Platform経由

## リファレンス

- [リポジトリ（SakanaAI/SakanaCode）](https://github.com/SakanaAI/SakanaCode)
- [製品ページ sakana.ai/code](https://sakana.ai/code/)

## 元情報

- https://github.com/SakanaAI/SakanaCode
