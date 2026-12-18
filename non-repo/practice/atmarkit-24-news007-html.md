---
title: "「Gemini」「Claude Code」「Codex」　全社展開・本番実装に役立つ5つのポイント"
url: "https://atmarkit.itmedia.co.jp/ait/spv/2605/24/news007.html"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "concept"
tags: ["AI駆動開発", "ハーネスエンジニアリング", "Claude Code", "Codex", "スキル", "AGENTS.md"]
source: "auto"
source_name: "atmarkit.itmedia.co.jp"
added_date: "2026-12-09"
space_id: 134
---

# 「Gemini」「Claude Code」「Codex」　全社展開・本番実装に役立つ5つのポイント

## 概要

Gemini、Claude Code、CodexといったAIコーディングツールを個人利用から全社展開・本番実装へ進めるには、ツール自体よりも開発プロセスの再設計が不可欠だと整理する記事。Claude Codeでは.claudeフォルダへの設定集約による自律化、Codexでは新人同様のオンボーディングからSkill共有、AGENTS.mdを用いたハーネスエンジニアリングへの段階的移行が紹介される。AIをチームの一員として組み込み、作業手順や文脈を共有資産化する考え方が中心である。

## 要点

- 個別プロンプトではなく設定による自律化が要点で、Claude Codeではプロジェクト固有のルールを.claudeフォルダに定義し、文脈を理解したチームメンバーのように振る舞わせる
- .claudeで最初に理解すべき要素としてCLAUDE.mdのほか、skills/とagents/がある。skills/は指示なしでも状況判断で自動で呼び出されるワークフロー、agents/はセキュリティチェックやコードレビューなど役割特化のサブエージェントを定義する
- Codexの全社展開は3段階で進める。スコープの限られたタスクから新人同様にオンボーディングし、次に良い作業手順をSkillとして共有ディレクトリに置いてチームへ広め、最後にハーネスエンジニアリングで自律実行を目指す
- Skillの共有先として.codex配下の共有ディレクトリが挙げられ、SlackやLinearと連携すればSlackで@Codexとメンションするだけでコード修正が走る運用も可能になる
- AGENTS.mdは地図として位置付けられ、特定の状況でどのツールを使うべきかという道筋を定義することで、逐一の指示なしにエージェントが業務を遂行できるようにする
- Wikiの構造やリンク設計などのルールを記述するスキーマは、AIコーディングツールではCLAUDE.mdやAGENTS.mdに相当し、文脈共有の基盤になる

## リファレンス

- [「Gemini」「Claude Code」「Codex」　全社展開・本番実装に役立つ5つのポイント - ＠IT](https://atmarkit.itmedia.co.jp/ait/spv/2605/24/news007.html)

## 元情報

- https://atmarkit.itmedia.co.jp/ait/spv/2605/24/news007.html
