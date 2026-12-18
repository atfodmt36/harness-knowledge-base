---
title: "Agent Harness Engineering"
url: "https://www.howard86.com/articles/agent-harness-engineering/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ループエンジニアリング", "ガードレール", "E2Eテスト"]
source: "auto"
source_name: "www.howard86.com"
added_date: "2026-12-03"
space_id: 98
---

# Agent Harness Engineering

## 概要

エージェントハーネスエンジニアリングを、AIコーディングエージェントが複数のコンテキストウィンドウにまたがって信頼できる作業を続けるための環境・成果物・フィードバックループの設計 discipline として整理した解説記事。エンジニアの仕事はコードを書くことから、意図の明示、コンテキストの構造化、不変条件の強制、検証パイプラインの構築へ移ると論じる。Anthropicの2エージェント方式とOpenAI Codexチームのリポジトリ中心の実践を対比し、さらにSymphonyのような常駐サービス型ハーネスへの進化までを扱う。

## 要点

- 根本問題はエージェントが離散的なセッションと限られたコンテキストウィンドウで働くことであり、複数セッションにまたがる持続的で信頼できる作業には環境・成果物・フィードバックループの設計が必要になる
- Anthropicの2エージェント構成：Initializerが初回のみinit.sh、claude-progress.txt、passesフラグ付きJSON機能リストを用意し、Coding agentは以降、進捗とgit履歴を読み、スモークテスト後に1機能だけ実装・検証してクリーンな状態でコミットする
- JSON機能リストは説明を削除・編集させず、検証後にpassesをfalseからtrueへ変えるだけにすることで、完了判定と進捗の引き継ぎを機械的に扱えるようにする。WebアプリではPuppeteer MCPによるE2E確認が例示される
- OpenAIの原則はリポジトリが唯一の記録源であること：Slackやドキュメントや人の頭の中の情報はエージェントに見えないため、バージョン管理されたリポジトリ内成果物に寄せる。AGENTS.mdは百科事典ではなく約100行の目次として詳細ドキュメントへの地図にする
- 大規模化では実装ではなく不変条件を強制する。OpenAIの例ではドメインごとにTypes→Config→Repo→Service→Runtime→UIの層を固定し、横断的関心事は単一のProvidersインターフェース経由に限定する
- 発展形としてハーネスのサービス化がある。SymphonyはLinearをポーリングする常駐デーモンで、チケットごとに隔離されたワークスペースとCodex App Serverセッションを割り当てる

## リファレンス

- [Agent Harness Engineering - Howardism](https://www.howard86.com/articles/agent-harness-engineering/)
- [OpenAI: Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

## 元情報

- https://www.howard86.com/articles/agent-harness-engineering/
