---
title: "github/spec-kit — GitHub公式の仕様駆動開発（SDD）ツールキット"
url: "https://github.com/github/spec-kit"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["Spec Kit", "仕様駆動開発", "SDD", "GitHub公式", "constitution", "Stars約15.1万"]
source: "user"
source_name: "GitHub / GitHub 公式"
added_date: "2026-11-25"
space_id: 12
---

# github/spec-kit — GitHub公式の仕様駆動開発（SDD）ツールキット

## 概要

GitHub公式の仕様駆動開発ツールキット（Stars約15.1万、2026-11-25時点、MIT）。プロジェクトの原則（constitution）を一度定め、機能ごとに specify→plan→tasks→implement→converge を回し、仕様を計画・実装・収束まで一貫させる。現在はSDDに加えてバグ修正プロセスとアイデア評価プロセスも同梱し、拡張（extension）・プリセット・ワークフロー・バンドルといった組み立て部品で自社プロセスに寄せられる。35前後のコーディングエージェントと連携する。

## 要点

- 最小フロー: /speckit-constitution（原則）→ /speckit-specify（仕様）→ /speckit-plan → /speckit-tasks → /speckit-implement → /speckit-converge を収束判定まで繰り返す
- 導入は uv tool install specify-cli の後、specify init <project> --integration <agent>
- カスタマイズの層が設計されている: テンプレートや用語を変える preset、コマンドや品質ゲートを足す extension、組織標準の強制、プロジェクト限定の上書き
- コミュニティカタログは監査や推奨ではないので、導入前にソースを確認せよと明記されている

## リファレンス

- [リポジトリ](https://github.com/github/spec-kit)
- [Spec-Driven and Test-Driven Development with Spec Kit and Specky](https://agenticdevopsplatform.ai/decks/SpecDrivenTestDrivenDevelopmentSpecky_Deck_v1_0_0_2026-06-10_multi.html)
- [Spec-Driven Development: How It Differs from TDD and BDD, and How to Run It with AI Agents](https://riddam.github.io/engineering/spec-driven-development-tdd-bdd-ai-agents/)
- [Spec-Driven Development With AI Coding Agents: How It Works](https://www.essentialcode.eu/blog/spec-driven-development-ai-agents/)
- [Specification-Driven Agent Development](https://www.agentic-patterns.com/patterns/specification-driven-agent-development)

## 元情報

- https://github.com/github/spec-kit
