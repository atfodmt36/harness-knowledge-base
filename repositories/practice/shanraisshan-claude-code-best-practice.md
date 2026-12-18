---
title: "shanraisshan/claude-code-best-practice — Claude Codeの概念・実物・Tipsを網羅する実践リファレンス"
url: "https://github.com/shanraisshan/claude-code-best-practice"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["Claude Code", "ベストプラクティス", "hooks", "Skills", "サブエージェント", "コンテキストエンジニアリング", "Stars約7.0万"]
source: "user"
source_name: "GitHub / shanraisshan"
added_date: "2026-12-04"
space_id: 106
---

# shanraisshan/claude-code-best-practice — Claude Codeの概念・実物・Tipsを網羅する実践リファレンス

## 概要

「vibe codingからagentic engineeringへ」を掲げるClaude Code実践リファレンス（Stars約7.0万、2026-12-04時点、MIT、コミット約3,000で活発に更新）。Subagents、Commands、Skills、Workflows、Hooks、MCP、Plugins、Settings、Memory、Checkpointing、Context WindowといったClaude Codeの概念ごとに、公式ドキュメントへのリンク（Best Practice）と実際に動く実装例（Implemented）を対で示すのが特徴。Tipsは84件超を収録し、主要ワークフロー（Matt Pocock Skills、Superpowers、ECC、Spec Kit、gstack、agent-skills、OpenSpec、GSD等）の流れを横並びで比較する表もある。ハーネス部品の「何が公式にあり、どう実装されているか」を引く辞書として使うリポジトリ。

## 要点

- 概念ごとに Best Practice（公式解説）と Implemented（.claude/ 配下の実物）を対で提示。hooksも .claude/hooks/ に実装例がある
- 編成パターンの実例: Command → Agent → Skill の orchestration-workflow を天気予報デモで実装し、Research → Plan → Execute → Review → Ship に主要ワークフローが収束することを示す
- Tips 84件超に加え、Agent Teams、Dynamic Workflows、Routines、Scheduled Tasks、Ultrareview等の新しい公式機能も追跡している
- 注意: コミュニティ製で規模が大きく更新も速いため、個別の記述は公式ドキュメントで裏取りしてから使うのが前提

## リファレンス

- [リポジトリ](https://github.com/shanraisshan/claude-code-best-practice)
- [Claude Code 公式ドキュメント](https://code.claude.com)

## 元情報

- https://github.com/shanraisshan/claude-code-best-practice
