---
title: "open-gsd/gsd-pi — GSDの現行系、計画・実装・検証を回すローカルファーストなコーディングエージェント"
url: "https://github.com/open-gsd/gsd-pi"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["GSD", "仕様駆動開発", "コンテキストエンジニアリング", "自律実行", "worktree", "検証", "Stars約1,500"]
source: "auto"
source_name: "GitHub / open-gsd"
added_date: "2026-12-26"
space_id: 251
---

# open-gsd/gsd-pi — GSDの現行系、計画・実装・検証を回すローカルファーストなコーディングエージェント

## 概要

メタプロンプティング、コンテキストエンジニアリング、仕様駆動開発のシステム「GSD」の現行開発系（Stars約1,500、Forks約130、2026-12-26時点、MIT、最新リリース v1.23.0）。前身の gsd-build/gsd-2（Stars約7,700）はアーカイブされ「GSD 2 Has Moved」として本リポジトリへの移転を告知しており、既登録の open-gsd/gsd-core（旧get-shit-done系）とは別系統の受け皿になる。GSD Pi はローカルファーストのコーディングエージェントとして、仕事をマイルストーン／スライス／タスクに分解し、auto モードで計画・実装・検証・前進を回す。要件・決定・実行メモ・生成計画・要約・検証証跡は .gsd/ にプロジェクトメモリとして残り、実装は Git worktree で隔離してレビュー可能なメイン作業ツリーを保つ。Claude Code や Cursor Agent など外部CLIプロバイダを含むマルチプロバイダのモデルルーティングにも対応する。

## 要点

- 移転の経緯が明確: gsd-build/gsd-2 のREADMEが移転先として本リポジトリを指定し、アーカイブ済み。公開開発は v1.0.0 のクリーンな基線から再開され、旧履歴はアーカイブとして分離された
- auto モードが計画・実装・検証・進行を担い、状態はローカルDBに保持しつつレビュー用に Markdown へ投影する二層構造
- 検証ゲートが段階化されている: verify:fast（スキャンとポリシー）、verify:pr（ビルド＋型チェック＋単体テスト）、verify:merge（CIブロッキングと同等）の3段をPR前にローカルで回せる
- セッションコマンドは /gsd auto、/gsd quick、/gsd status 等。quick は非対話実行で構造化結果と意味のある終了コードを返すため自動化に組み込める

## リファレンス

- [リポジトリ（open-gsd/gsd-pi）](https://github.com/open-gsd/gsd-pi)
- [前身リポジトリ（gsd-build/gsd-2、アーカイブ済み）](https://github.com/gsd-build/gsd-2)
- [関連リポジトリ: open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)

## 元情報

- https://github.com/open-gsd/gsd-pi
