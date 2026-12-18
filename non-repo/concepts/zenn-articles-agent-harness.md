---
title: "Agent Harnessとは？"
url: "https://zenn.dev/shu279/articles/agent-harness"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "Hooks", "ガードレール", "Lint", "型チェック"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-02"
space_id: 90
---

# Agent Harnessとは？

## 概要

Agent Harnessの全体像を構成要素から整理した概念解説。LLM、Tool、Session、Context管理、Agent Loop、Hooks、Skills、権限制御などを分けて説明し、モデル外側の仕組みがエージェントの実行を支えることを示す。さらにHarness Engineeringによる誤実装の予防と決定論的な検出、人間レビューの絞り込み、悪いパターンの増殖を防ぐCodebase Gardeningまでを一体として扱う。

## 要点

- HarnessはLLMの判断をTool実行につなぐ層で、Agent Loop・Session・Context・権限・Subagentを管理する。AgentはLLM単体ではなくLLMとHarnessの組合せとして定義される
- Agent Loopは、Modelが次の処理を判断してTool Callを要求し、Harnessが実行してTool Resultを返し、次の判断につなげる反復である。LLM自体はファイル編集やコマンド実行ができない
- Harness Engineeringは、アーキテクチャとAPI設計で誤った実装を表現しにくくし、型システム・Lint・テストで違反を決定論的に検出し、Runtime Verification／Formal Verificationで挙動と不変条件を確かめ、残った判断のみ人間がレビューする考え方
- HooksはTool実行前後やAgentのライフサイクルなど特定イベントで自動実行される処理を定義する仕組みであり、Permission RuleやSandboxそのものとは区別される。権限制御はSandbox・Permissions・Hooks等で操作範囲を制御する
- Skillsは特定作業の手順・スクリプト・参考資料のセットで、.agents/skills/配下に配置する形式が示される。MCPで外部Toolを追加できるが、作業の継続性や安全性はそれだけでは保証されない
- Codebase Gardeningは、AI Agentが既存の悪いパターンを模倣・増殖させたり技術的負債を蓄積させたりしないよう、コードベースを継続的に整理・改善する実践として位置づけられる

## リファレンス

- [Agent Harnessとは？（Zenn）](https://zenn.dev/shu279/articles/agent-harness)

## 元情報

- https://zenn.dev/shu279/articles/agent-harness
