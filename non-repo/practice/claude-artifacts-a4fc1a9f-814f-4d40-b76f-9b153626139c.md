---
title: "Harness Engineering for AI-Agent Software Delivery: What to Build and When (October 2026) - Claude"
url: "https://claude.ai/public/artifacts/a4fc1a9f-814f-4d40-b76f-9b153626139c"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "Hooks", "ガードレール", "コードレビュー"]
source: "auto"
source_name: "claude.ai"
added_date: "2026-12-02"
space_id: 89
---

# Harness Engineering for AI-Agent Software Delivery: What to Build and When (October 2026) - Claude

## 概要

AIエージェントによるソフトウェア配信で、何をいつ構築すべきかをStripe、Spotify、OpenAI等の公開事例と研究から整理した2026年10月時点の総説である。モデル選択や長大な指示ファイルよりも、決定的なフィードバックループ、隔離環境、レビューとマージの統制といったハーネスが成果を左右すると主張する。構築を初期と中期の段階に分け、エージェントの失敗を再発防止の仕組みへ還元する考え方や、指標による継続評価の必要性も示している。

## 要点

- 自律化より検証を先に構築する：高速テスト、カスタムLint、構造的制約、ブラウザ／可観測性へのアクセスといった決定的なフィードバックループ、隔離されたサンドボックス、レビュー／マージ統制が中核で、モデル選択や長大な指示ファイルの寄与は相対的に小さいとされる
- 初期（0〜8週）の最小構成：タスクごとのサンドボックス、目次として機能する約100行のAGENTS.md／CLAUDE.md、StopフックやPR前ゲートで強制する1分未満のローカル検証コマンド、エージェントが読めるLint／テストエラー、デフォルト拒否の権限とネットワーク出口、人間の承認を残すブランチ保護
- 中期（2〜6カ月）の拡張：適用範囲を判定するLLM-as-judgeとAIコードレビューからなる独立検証層、E2E／ブラウザと一時的な可観測性アクセス、リスク段階に応じた自動マージ（マージキュー、機能フラグ、カナリア併用）、成功率・マージ済みPR当たりコスト・変更失敗率を追うハーネス評価スイート
- コンテキストはマニュアルではなく地図にする：OpenAIでは巨大な単一AGENTS.mdが失敗し、約100行の入口からバージョン管理されたdocs／を参照する方式へ移行し、Linterとドキュメント整備エージェントで鮮度を保つ
- ハーネスだけでも成果は大きく変わりうる：LangChainはモデルをgpt-5.2-codexに固定し自己検証・トレーシング・完了前チェックリスト等を変更しただけで、Terminal Bench 2.0が52.8%から66.5%に上がったと報告される（ベンダー報告）
- 生産性の見出しには懐疑的に向き合う：METRのRCTでは2025年初頭に経験豊富な開発者で19%の減速が測られ2026年の追跡は結論が出ておらず、DORA 2025はAI導入をスループット向上と不安定さの増大の双方に結びつけている

## リファレンス

- [Harness Engineering for AI-Agent Software Delivery: What to Build and When (October 2026) - Claude](https://claude.ai/public/artifacts/a4fc1a9f-814f-4d40-b76f-9b153626139c)

## 元情報

- https://claude.ai/public/artifacts/a4fc1a9f-814f-4d40-b76f-9b153626139c
