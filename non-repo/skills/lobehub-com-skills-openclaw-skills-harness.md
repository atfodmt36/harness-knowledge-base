---
title: "harness | Skills Marketplace · LobeHub"
url: "https://lobehub.com/skills/openclaw-skills-harness"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "service"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Lint", "ガードレール", "CI/CD"]
source: "auto"
source_name: "lobehub.com"
added_date: "2026-12-20"
space_id: 208
---

# harness | Skills Marketplace · LobeHub

## 概要

LobeHubのSkills Marketplaceに掲載されたスキル「harness」の紹介ページで、任意のコードリポジトリをエージェントファーストな作業空間へ変換する足場を提供する。短いAGENTS.mdの目次と構造化されたdocs/知識ベースを自動生成し、段階的に文脈を開示することでエージェントの読み込みを絞る。あわせてエージェント可読なカスタムリンター、CIによる強制、doc-gardening、実行計画テンプレートを用意し、規約を文書だけでなく検証可能な形で運用する。対応言語はRust、Go、TypeScript、Pythonである。

## 要点

- AGENTS.mdを約100行の目次に絞り、L1はAGENTS.mdを常時、L2はdocs/をコーディング前に、L3はソースファイルを必要時に読む3層のプログレッシブ・ディスクロージャでコンテキストを制御する
- docs/にARCHITECTURE（層図と依存ルール）、QUALITY（カバレッジ目標とセキュリティ不変条件）、CONVENTIONS（言語別命名規則）、COORDINATION（マルチエージェントの担当と競合解決）を自動生成する
- scripts/agent-lint.shのエラーは LINT ERROR [rule-id] にWHAT（なぜ問題か）／FIX（具体的な修正手順）／REF形式を付け、エージェントがそのまま修正できるフィードバックにする
- CIによる強制フック、doc-gardeningツール、実行計画テンプレートを備え、四半期ごとの --audit でハーネスの鮮度を確認する運用を提案する
- 対応言語はRust、Go、TypeScript、Python（pyproject.toml、uv/pytest対応は2026-03-09追加）。既存のAGENTS.mdは --force なしでは上書きしない
- OpenAI Codexチームのエージェントファーストなハーネス・パターンを任意のリポジトリ向けに実装し、Agent Tool Design Guidelines（2026-03-09）で検証したとされる

## リファレンス

- [harness | Skills Marketplace · LobeHub](https://lobehub.com/skills/openclaw-skills-harness)

## 元情報

- https://lobehub.com/skills/openclaw-skills-harness
