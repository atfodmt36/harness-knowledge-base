---
title: "strongdm/attractor — ソフトウェアファクトリー用コーディングエージェントの自然言語仕様（NLSpec）"
url: "https://github.com/strongdm/attractor"
category: "概念・基礎"
category_slug: "concepts"
frame: "repositories"
kind: "repo"
tags: ["NLSpec", "仕様駆動開発", "ソフトウェアファクトリー", "エージェントループ", "StrongDM", "自律実行", "Stars約1,400"]
source: "auto"
source_name: "GitHub / StrongDM"
added_date: "2026-12-26"
space_id: 250
---

# strongdm/attractor — ソフトウェアファクトリー用コーディングエージェントの自然言語仕様（NLSpec）

## 概要

StrongDMが公開する、非対話型コーディングエージェント「Attractor」の自然言語仕様（NLSpec）集（Stars約1,400、Forks約200、2026-12-26時点、Apache-2.0）。実装コードではなく、人間が読めてコーディングエージェントがそのまま実装・検証に使える仕様文書そのものを配布し、「この仕様を実装せよ」という一文のプロンプトで各利用者が自分のソフトウェアファクトリー向けAttractorを構築する前提になっている。中核はAttractor本体の仕様、コーディングエージェントループの仕様、統一LLMクライアントの仕様の3点で、エージェントループとLLM SDKを自前で制御することを強く推奨する点に、ハーネスをブラックボックス化しない姿勢が表れている。仕様駆動開発を「仕様からコードを生成する」段階から「仕様自体が配布物になる」段階へ進めた事例。

## 要点

- 配布物は3つのNLSpec: attractor-spec.md（本体）、coding-agent-loop-spec.md（エージェントループ）、unified-llm-spec.md（統一LLMクライアント）
- NLSpecの定義は「コーディングエージェントが直接使って振る舞いを実装・検証できる、人間可読な仕様」。仕様と実装の距離をエージェント前提に設計している
- 構築方法は Claude Code、Codex、OpenCode、Amp、Cursor 等の現代的コーディングエージェントへリポジトリURLを渡して実装させるだけ、という徹底したエージェント前提の運用
- 自前のエージェントループと統一LLM SDKの併用は必須ではないとしつつ、スタックを制御することが強い基盤になると明記する

## リファレンス

- [リポジトリ（strongdm/attractor）](https://github.com/strongdm/attractor)

## 元情報

- https://github.com/strongdm/attractor
