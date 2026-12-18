---
title: "walkinglabs/learn-harness-engineering — ハーネスエンジニアリングを0から学ぶプロジェクト型無料コース"
url: "https://github.com/walkinglabs/learn-harness-engineering"
category: "概念・基礎"
category_slug: "concepts"
frame: "repositories"
kind: "repo"
tags: ["ハーネスエンジニアリング", "コース", "学習", "ループエンジニアリング", "検証", "Claude Code", "Codex", "Stars約2.6万"]
source: "user"
source_name: "GitHub / walkinglabs"
added_date: "2026-11-29"
space_id: 73
---

# walkinglabs/learn-harness-engineering — ハーネスエンジニアリングを0から学ぶプロジェクト型無料コース

## 概要

AIコーディングエージェントを信頼できるものにするための環境・状態管理・検証・制御機構の作り方を学ぶ、プロジェクト型の無料コース（Stars約2.6万、2026-11-29時点、MIT、日本語を含む16言語対応）。講義14本と実習8件で構成され、同じElectronアプリを題材にハーネスを段階的に作って固めていく。OpenAIのHarness engineeringやAnthropicの長時間実行ハーネス設計を主要な典拠とし、2026年7〜8月にはループエンジニアリングとグラフエンジニアリングの講義、Pi／Claude Code／Codex／DeepSeekのハーネス設計分解も追加された。付属のharness-creatorスキルで自分のプロジェクト向けハーネス（AGENTS.md、機能リスト、init.sh、検証ワークフロー）を足場作りできる。

## 要点

- ハーネスを5つのサブシステムで捉える: Instructions（AGENTS.md等、段階的開示）、State（progressや機能リスト、Git履歴）、Verification（テスト・Lint・型チェック・スモーク実行）、Scope（1回に1機能、完了の定義）、Session Lifecycle（開始時の初期化と終了時のクリーン状態・引き継ぎ）
- 検証を通ったときだけエージェントを止める、という考え方が全体を貫く: モデルが賢いのではなく、ハーネスがモデルの出力を信頼できるものにする
- 講義は『有能なエージェントがなぜ失敗するか』から始まり、手動プロンプトから自律ループへ、さらに単一ループからグラフエンジニアリングへと進む。ループの6要素（自動化、worktree、スキル、コネクタ、サブエージェント、外部状態）と生成／評価の分離も扱う
- 実習8件はすべて同じアプリを題材にし、最初の自動ループ構築、maker-checkerループ、ワークフローをグラフとして描く実習までを含む。テンプレート（goal、loop-state、maker／checkerプロンプト）がそのまま使える形で付く
- Claude CodeとCodexの両方を対象とし、主要製品のハーネス設計を同じ5サブシステムの枠組みで逆解析する分解記事が教材に含まれる

## リファレンス

- [リポジトリ](https://github.com/walkinglabs/learn-harness-engineering)
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)
- [Anthropic: 長時間実行Agentのハーネス設計](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

## 元情報

- https://github.com/walkinglabs/learn-harness-engineering
