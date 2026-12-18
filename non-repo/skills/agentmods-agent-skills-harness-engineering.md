---
title: "harness-engineering — Skill for Codex by fiveonecode/agent-skills"
url: "https://agentmods.dev/skills/fiveonecode/agent-skills/harness-engineering"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "service"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "AGENTS.md", "コードレビュー", "CI/CD"]
source: "auto"
source_name: "agentmods.dev"
added_date: "2026-12-12"
space_id: 152
---

# harness-engineering — Skill for Codex by fiveonecode/agent-skills

## 概要

agentmods.devで公開されている、Codex向けスキル「harness-engineering」の紹介ページである。AIエージェントが実装の多くを担い、人間がアーキテクチャやルール、レビューを導く前提で、リポジトリ側の働き方を整える実践集だと説明されている。AGENTS.mdやコントリビュータ向け案内、タスク分割、CIチェック、マージ運用、クリーンアップを改善し、指示の曖昧さや同じ失敗の繰り返しを減らすことを狙う。SKILL.mdではまず現行ハーネスを点検し、プロンプトからマージまでの経路と具体的な失敗モードを洗い出す手順が示されている。

## 要点

- 適用対象はAGENTS.md、コントリビュータ向け案内、タスク分割、CIチェック、マージ運用、クリーンアップであり、作業ルールをリポジトリに記録して指示の曖昧さ、同じ失敗の繰り返し、マージ競合、遅いレビュー、不安定な品質チェックを減らす
- ワークフロー第1段階ではAGENTS.md、コントリビュータ文書、CIワークフロー、リポジトリ内スクリプトを点検し、プロンプトからマージ済み変更までの実際の経路を把握する
- 失敗モードとして曖昧な指示、繰り返されるミス、遅いレビュー、マージ競合、古い文書、ノイズの多いCIを具体的に列挙してから改善する進め方を取る
- 運用境界の定義では意思決定を層別に分け、人間の層にはアーキテクチャ、判断の嗜好、ポリシーなどが置かれる
- Codex向けでagents/openai.yamlを備え、SKILL.mdは98行。プログレッシブ・ディスクロージャにより常駐時は名前と説明のみで67トークン、起動時に924トークンとされる
- 導入はnpx agentmods add skills/fiveonecode/agent-skills/harness-engineering、またはnpx skills add fiveonecode/agent-skills --skill harness-engineeringで行える。セキュリティスキャンは26ルールで検出0件・グレードAだが、ページ自身が安全性の保証ではないと注記している

## リファレンス

- [harness-engineering — Skill for Codex by fiveonecode/agent-skills（agentmods.dev）](https://agentmods.dev/skills/fiveonecode/agent-skills/harness-engineering)
- [fiveonecode/agent-skills（GitHub）](https://github.com/fiveonecode/agent-skills)

## 元情報

- https://agentmods.dev/skills/fiveonecode/agent-skills/harness-engineering
