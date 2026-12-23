---
title: "adobe/ai-repo-harness-guide — Adobe公式のリポジトリハーネス実践ガイドと構築・点検スキル"
url: "https://github.com/adobe/ai-repo-harness-guide"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["ハーネス", "公式ガイド", "Adobe", "スキル", "リポジトリ設計", "Claude Code", "Cursor", "Copilot"]
source: "auto"
source_name: "GitHub / adobe"
added_date: "2026-12-23"
space_id: 228
---

# adobe/ai-repo-harness-guide — Adobe公式のリポジトリハーネス実践ガイドと構築・点検スキル

## 概要

Adobeが公開する、AIコーディングエージェント向け「リポジトリハーネス」（リポジトリ内に置く制御システム）の実践ガイドと、そのまま使えるスキル2種を収めたリポジトリ（Stars 14、2026-12-23時点、Apache-2.0。Starsは小さいがAdobe公式の原典として採用）。ガイドは全10章で、プロンプトの先にある問題設定、ハーネスの定義と5つの制御レイヤー、7つの構成部品、エージェントの動き方、リファレンスレイアウト、構築手順、既存の部分的実装からの移行、最新に保つ運用までを扱う。加えて、ハーネスを新規構築・移行する harness-setup と、健全性チェック・監査を行う harness-inspect の2スキルが同梱され、Claude Code・GitHub Copilot・Cursorで使える（.agents/skills/ を読むエージェントならインストール不要）。ガイド全文は opensource.adobe.com でも公開されている。

## 要点

- ハーネスを「リポジトリローカルな制御システム」と定義し、5つの制御レイヤーと7つの具体部品に分解して、成熟度のスペクトラムで段階的に導入できる形に整理した公式ガイド
- 構築は第7章のステップバイステップ（発見用プロンプト付き）、移行は第8章で散らかったスキャフォールディングを正規構造へ寄せる手順が示される
- harness-setup（新規構築・移行）と harness-inspect（ヘルスチェック・監査）の2スキルがガイドと対になり、Claude Code／Copilot／Cursorのプラグインマニフェスト経由でも導入できる
- 第9章はハーネスを最新に保つ点検プロンプトと点検頻度（ケイデンス）を扱い、作って終わりにしない運用面までカバーする
- リポジトリ自体が AGENTS.md／CLAUDE.md／INVARIANTS.md や pre-commit 設定を持つなど、ガイドの主張を自リポジトリで実践している

## リファレンス

- [リポジトリ（adobe/ai-repo-harness-guide）](https://github.com/adobe/ai-repo-harness-guide)
- [ガイド公開サイト（opensource.adobe.com）](https://opensource.adobe.com/ai-repo-harness-guide)

## 元情報

- https://github.com/adobe/ai-repo-harness-guide
