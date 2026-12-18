---
title: "【2026年】Claude Codeのハーネスエンジニアリングを振り返る"
url: "https://zenn.dev/aoken/articles/d4b13cef6f458c"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "Claude Code", "Hooks", "ガードレール"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-15"
space_id: 172
---

# 【2026年】Claude Codeのハーネスエンジニアリングを振り返る

## 概要

2026年のClaude Code利用がプロンプトの工夫からハーネスエンジニアリングへ移行した流れを、Anthropic公式ドキュメント等の一次情報を基に振り返る解説記事。モデルと内蔵ハーネスが強くなったことで、かつての定石が不要になる「足し算から引き算へ」の反転を中心に据える。2025年11月から2026年11月までを4フェーズに分け、2026年11月時点で実践すべき4つの設計柱と「やめてもよいこと」を棚卸しする。

## 要点

- Agent = Model + Harnessと捉え、Claude Code本体のInner Harness（エージェントループ、Auto mode分類器、自動コンパクション、自動サブエージェント委任、Auto Memory）と、開発者が構築するOuter Harness（CLAUDE.md、.claude/rules/、Skills、Hooks、Permission、Sandbox、テスト、CI）に分けて設計する
- 2026年の構造的反転は足し算から引き算へ：長大なCLAUDE.md、セッションごとの手動コンテキストリセット、細かいスプリント分割、全コマンドの手動承認は、Opus 4.5以降のモデル進化と内蔵機能の成熟で次々不要になった
- 変遷は4期に整理される：第1期（2025.11-2026.02）重装足場の構築、第2期（2026.02-04）理論化と引き算の開始、第3期（2026.04-09）内蔵ハーネスの自律化、第4期（2026.10-11）検証と記憶の最適化
- 並列ClaudeによるCコンパイラ構築事例の教訓は、自律エージェントの品質は厳密な検証器を用意できるかで決まること。current_tasks/のロックファイルとGit同期で協調し、GCCを正解基準（Oracle）とする検証ループを回した
- 安全は多層防御で分離する：OSレベルSandbox（macOS Seatbelt／Linux bubblewrap）で権限プロンプトを84%削減し環境層でまず隔離、Auto mode分類器が実世界への影響と意図で補完する。決定論的制御（Hooks／Deny／Sandbox）と非決定論的制御も分ける
- 自律実行の標準機能として--worktree、完了条件まで反復する/goal、/loop、ifフィルタ対応の34種Hooks、/sandbox、オンデマンド知識のSkillsが揃い、第4期には公式のWhat you can stop doing、/doctor prompt-audit、3重検証ループと自律的記憶整理が示された

## リファレンス

- [【2026年】Claude Codeのハーネスエンジニアリングを振り返る（Zenn）](https://zenn.dev/aoken/articles/d4b13cef6f458c)
- [Claude Code公式ドキュメント](https://code.claude.com/docs)
- [Martin Fowler（Birgitta Böckelerによるハーネス整理の掲載先）](https://martinfowler.com/)

## 元情報

- https://zenn.dev/aoken/articles/d4b13cef6f458c
