---
title: "Harness Engineering Best Practices from Anthropic and OpenAI"
url: "https://gist.github.com/celesteanders/21edad2367c8ede2ff092bd87e56a26f"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ループエンジニアリング", "ガードレール", "型チェック"]
source: "auto"
source_name: "gist.github.com"
added_date: "2026-11-29"
space_id: 72
---

# Harness Engineering Best Practices from Anthropic and OpenAI

## 概要

Anthropic、OpenAIおよびコミュニティの知見を統合し、自律型コーディングエージェント向けハーネスの設計・運用原則をまとめたガイド。役割分離したマルチエージェント構成、コンテキストに依存しない状態永続化、再現可能なセッション手順、自動検証によるフィードバックなどを体系化している。コンテキストを希少資源として扱い、モデルの進化に合わせてハーネス自体も見直すべきだとする視点が特徴である。

## 要点

- 役割分離したマルチエージェント構成を推奨する：Plannerは短い指示を製品・上位設計中心の仕様に展開し細部まで規定しすぎない、Generatorは仕様に対して1機能ずつ実装する、Evaluatorは利用者視点で実行・採点し具体的に差し戻す。自己評価は甘くなりがちなためEvaluatorが重要とされる
- 最初は単一エージェントのループから始め、複雑さが要求してからマルチエージェント化する。セッションごとに新しいコンテキストを作るコンテキストリセットを基本とし、圧縮だけに頼らない。ただしモデル性能向上で不要になる可能性も含め再評価する
- 状態はコンテキストではなく構造化ファイルに永続化する。タスク／機能リストはMarkdownではなくJSONで管理し単一の真実の源とし、リポジトリ自体を記録の基盤とする。AGENTS.md／CLAUDE.mdは百科事典ではなく地図として簡潔に保つ
- セッションは定型化する：進捗メモ・タスクリスト・直近のGit履歴を読むOrient、初期化スクリプトで開発サーバ等の前提を揃えるSetup、新規作業前に既存機能が動くか確認するVerify baselineの順で進める
- 自動検証をバックプレッシャーとしてループに組み込む。型チェッカ、リンタ、テストスイート、静的解析、セキュリティスキャナなど、不正な出力を却下できる仕組みで生成を律する
- コンテキストは希少資源として扱い、消費が増えるほど成果が悪化すると捉える。高コストな作業はサブエージェントへ委譲し主コンテキストはスケジューラに徹する。あわせてプレースホルダ実装の防止や、OSレベルのサンドボックスを含む多層防御によるセキュリティが挙げられる

## リファレンス

- [Harness Engineering Best Practices from Anthropic and OpenAI (Gist)](https://gist.github.com/celesteanders/21edad2367c8ede2ff092bd87e56a26f)

## 元情報

- https://gist.github.com/celesteanders/21edad2367c8ede2ff092bd87e56a26f
