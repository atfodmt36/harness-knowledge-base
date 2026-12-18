---
title: "harness | Skills Marketplace · LobeHub"
url: "https://lobehub.com/nl/skills/openclaw-skills-harness"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "service"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Lint", "ガードレール", "Hooks"]
source: "auto"
source_name: "lobehub.com"
added_date: "2026-12-18"
space_id: 195
---

# harness | Skills Marketplace · LobeHub

## 概要

任意のコードリポジトリをエージェント優先の作業空間に変換するスキャフォールド型スキル「harness」の、LobeHubマーケットプレイス掲載ページ。短いAGENTS.mdを目次とする3層のコンテキスト設計、構造化されたdocs/知識ベース、エージェント可読なリンタ、CI強制や実行計画テンプレートを一括で生成する。OpenAI Codexチームのハーネスエンジニアリングのパターンを他リポジトリへ適用するための実践資産である。

## 要点

- AGENTS.mdは約100行の目次に抑え、L1はAGENTS.mdを常時、L2はdocs/をコーディング前に、L3はソースファイルを必要時にgrep/readするという3層のプログレッシブ・ディスクロージャ／コンテキスト規律を強制する
- docs/に知識ベースを自動生成する：ARCHITECTURE.md（層図と依存ルール）、QUALITY.md（カバレッジ目標とセキュリティ不変条件）、CONVENTIONS.md（言語別の命名規則）、COORDINATION等
- エージェント可読なカスタムリンタを用意し、scripts/agent-lint.shのエラーは LINT ERROR [<rule-id>] 形式とWHAT／FIX／REF形式で、問題・修正方法・参照先をエージェントがそのまま行動できる形で返す
- CIによる強制フック、実行計画テンプレート、doc-gardeningツールも含み、四半期ごとに--auditでハーネスの鮮度を確認する運用を提示する
- 対応言語はRust、Go、TypeScript、Python。既存のAGENTS.mdは--forceフラグなしでは上書きしない安全策を持つ。OpenAI Codexチームのエージェント優先ハーネスパターンの実装と位置づけられる

## リファレンス

- [harness | Skills Marketplace · LobeHub](https://lobehub.com/nl/skills/openclaw-skills-harness)

## 元情報

- https://lobehub.com/nl/skills/openclaw-skills-harness
