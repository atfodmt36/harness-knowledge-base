---
title: "DenisSergeevitch/agents-best-practices — プロバイダ中立のハーネス設計・監査スキル"
url: "https://github.com/DenisSergeevitch/agents-best-practices"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["agents-best-practices", "ハーネスエンジニアリング", "ハーネス", "スキル", "ガードレール", "権限設計", "evals", "Stars約2,461"]
source: "user"
source_name: "GitHub / DenisSergeevitch"
added_date: "2026-12-13"
space_id: 160
---

# DenisSergeevitch/agents-best-practices — プロバイダ中立のハーネス設計・監査スキル

## 概要

CodexとClaude Codeの両方で使える、プロバイダ中立のAgent Skill（Stars約2,461、2026-12-13時点、MIT）。ルートの単一SKILL.mdと27本のトピック別リファレンスで、エージェントハーネスの設計、MVPブループリント生成、既存ハーネスの監査・リファクタ、説明を担う。中核の前提は「モデルが提案し、ハーネスが検証・認可・実行・記録して観測を返す」ことで、指示・コンテキスト構築・モデル呼び出し・ツール提案・検証・権限判定・実行または承認待ち・観測・次ステップというループを型として定義する。コーディングに限らず調査・サポート・運用・営業・財務・データ分析など、同じ実行規律が要るエージェント全般を対象にする。

## 要点

- リスククラスで権限を分ける: 読み取り・下書き・外部書き込み・破壊的操作・財務操作で承認経路を変え、高リスクな副作用にはモデル外の承認記録を必須とする
- 監査はループ予算（ステップ・ツール・時間・コスト）と終了理由、承認や計画をプロンプト外に保存すること、コンパクション時に有効な状態を復元することから始める
- リファレンスはMVPブループリント、常時稼働エージェント、リアルタイム音声、投機的ツール実行、適応型チーム、自己改善する再帰ハーネス、コンテキストとメモリ、プロンプトキャッシュ、セキュリティと可観測性、evalsまでをカバー
- 導入は npx skills add DenisSergeevitch/agents-best-practices -g、またはCodex/Claude Codeのスキルディレクトリへのclone。タスクごとに上流の最新リビジョンを確認し、古ければ自己更新する仕組みも持つ
- 多エージェントフレームワークではないこと、実行時の認可・サンドボックス・監査ログの代替にはならないことを明示する、監査優先の姿勢が特徴

## リファレンス

- [リポジトリ（DenisSergeevitch/agents-best-practices）](https://github.com/DenisSergeevitch/agents-best-practices)

## 元情報

- https://github.com/DenisSergeevitch/agents-best-practices
