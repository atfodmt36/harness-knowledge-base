---
title: "ハーネスエンジニアリングとは何か：プロンプト→コンテキスト→ハーネスへ至るAIエージェント設計の変遷"
url: "https://zenn.dev/yoshihiko555/articles/2984440c37ad9d"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "Hooks", "PreToolUse", "PostToolUse", "AI駆動開発"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-23"
space_id: 225
---

# ハーネスエンジニアリングとは何か：プロンプト→コンテキスト→ハーネスへ至るAIエージェント設計の変遷

## 概要

プロンプト、コンテキスト、ハーネスの3概念を階層的な包含関係として整理し、それぞれが何を解決しどこで限界を迎えたかを解説する記事である。ハーネスエンジニアリングを、モデル本体ではなくHooksやRules、サブエージェント、Sandboxなどモデルを取り囲む実行環境・検証ループを設計する技術と定義する。Claude Codeを具体例に構成要素を示し、SWE-benchで同一モデルでもスキャフォールドによりスコアが上がる事例で効果を裏づける。その先の課題として、設計と実装の乖離を埋める仕様駆動・テスト駆動のAI駆動開発を位置づけている。

## 要点

- 包含関係は Harness ⊃ Context ⊃ Prompt で、ハーネスはプロンプトの置換ではなく、1回の命令文やコンテキストウィンドウ全体より外側の実行環境を設計する技術として位置づけられる
- 対比軸は対象範囲・主要技法・代表ツールで整理される。プロンプトはFew-shot/CoT/ReAct、コンテキストはRAG/XML構造化/MCP/Memory管理、ハーネスはHooks/Rules/Subagent/Sandboxが中心になる
- Claude Codeを例にしたハーネスの構成要素は、Hooks、Rules/CLAUDE.mdによる不変の制約、Skills/Subagentsによる再利用可能なワークフロー、Tool Restrictions/Sandboxによる行動制約の4つである
- HooksにはPreToolUse/PostToolUse/UserPromptSubmit/SessionStartがあり実行ループへスクリプトを差し込める。サブエージェントはStatelessに独立コンテキストで並列実行し、本体のコンテキスト汚染を避ける
- SWE-benchでは同じモデルでも並列サンプリング・回帰テスト・拡張思考モードを組み合わせたカスタムスキャフォールドで約8ポイント向上したとされ、モデル世代交代1回分に匹敵する効果として示される
- ハーネスの先の課題として、設計書と実装の乖離を埋めるAI駆動開発（SDD/TDD）が挙げられ、実践順序はプロンプト、コンテキスト、Hooks・Rules・Skillの実装へ進むロードマップが提示される

## リファレンス

- [ハーネスエンジニアリングとは何か（Zenn原典）](https://zenn.dev/yoshihiko555/articles/2984440c37ad9d)
- [SWE-bench 論文 arXiv:2310.06770](https://arxiv.org/abs/2310.06770)

## 元情報

- https://zenn.dev/yoshihiko555/articles/2984440c37ad9d
