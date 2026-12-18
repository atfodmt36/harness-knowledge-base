---
title: "NousResearch/hermes-agent — 経験からスキルを自作・改善する自己改善ループ内蔵エージェント"
url: "https://github.com/NousResearch/hermes-agent"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["Hermes Agent", "自己改善ループ", "スキル自己生成", "Nous Research", "メモリ", "自律実行", "cron", "Stars約27.2万"]
source: "user"
source_name: "GitHub / Nous Research"
added_date: "2026-12-15"
space_id: 177
---

# NousResearch/hermes-agent — 経験からスキルを自作・改善する自己改善ループ内蔵エージェント

## 概要

Nous Research製の自己改善型AIエージェント（Stars約27.2万、2026-12-15時点、MIT）。最大の特徴は組み込みの学習ループで、複雑なタスクの後にスキルを自動作成し、利用中にスキル自体を改善し、知識の永続化を自ら促し、過去セッションをFTS5検索＋LLM要約で横断想起する。agentskills.io オープン標準に互換。ターミナルバックエンドはローカル/Docker/SSH/Modal/Daytona/Vercel Sandboxの6種＋プラグインで、cronスケジューラによる無人自動化、サブエージェントの並列委任、Telegram等のメッセージングゲートウェイも備える。自己改善ループとスキル自己生成の実装例として最大規模の参照先。

## 要点

- 閉じた学習ループ: エージェント管理メモリ＋定期的なナッジ、複雑タスク後の自律的スキル作成、スキル使用中の自己改善、セッション横断検索による想起
- モデルは固定されず、Nous Portal / OpenRouter / OpenAI / 自前エンドポイント等を hermes model で切替可能
- 実行環境は6種のターミナルバックエンド＋プラグイン。サーバレスではアイドル時に休止しコストを抑える
- 組み込みcronで日次レポート・夜間バックアップ・週次監査などを自然言語指定で無人実行できる

## リファレンス

- [リポジトリ（NousResearch/hermes-agent）](https://github.com/NousResearch/hermes-agent)
- [公式ドキュメント](https://hermes-agent.nousresearch.com)

## 元情報

- https://github.com/NousResearch/hermes-agent
