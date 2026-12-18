---
title: "wshobson/agents — 1つのMarkdown源泉を7ハーネスへ配るプラグイン／エージェント／スキル集"
url: "https://github.com/wshobson/agents"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["wshobson/agents", "マルチハーネス", "プラグイン", "スキル", "Claude Code", "Codex", "Copilot", "Stars約4.3万"]
source: "user"
source_name: "GitHub / wshobson"
added_date: "2026-11-28"
space_id: 67
---

# wshobson/agents — 1つのMarkdown源泉を7ハーネスへ配るプラグイン／エージェント／スキル集

## 概要

Claude Code、Codex CLI、Cursor、OpenCode、Antigravity CLI、GitHub Copilot、Pi の7ハーネスで共通利用できるプラグイン集（Stars約4.3万、2026-11-28時点、MIT）。部品は Claude Code プラグイン形式の Markdown で一度だけ書き、アダプタが各ハーネスの形式へ生成し、モデル別名やツール権限も変換する。収録はプラグイン93、エージェント199、スキル185、コマンド103。CIで生成物の検証と実CLIでの確認を行い、スキル評価（plugin-eval）と固定テストでの Verified ワークフロー測定も備える。「1つの源泉を複数ハーネスへ配る」設計の代表例。

## 要点

- 源泉は1つ: Claude Code プラグイン形式の Markdown で書き、アダプタが7ハーネス向け形式を生成。モデル別名（opus/sonnet等）とツール権限もハーネスごとに変換する
- 規模: プラグイン93（うち外部2）、エージェント199、スキル185、コマンド103。Python、JS/TS、コードレビュー、テスト、セキュリティ等の領域を覆う
- 品質評価: make validate 等で構造・生成物・文書を検証し、plugin-eval でモデル呼び出しなしの静的スキル評価もできる。LLMジャッジ層は実験的と明記
- Verified ワークフロー: 固定テストケースをハーネス×モデルで複数回実行し、信頼区間付きでスコアカードを公開する取り組みがある（有料版は別レイヤー）
- 導入: Claude Code / Codex / Cursor は各マーケットプレイスから、スキル単体は gh skill や npx skills でも入れられる

## リファレンス

- [リポジトリ](https://github.com/wshobson/agents)
- [Skills Docs による解説](https://skillsdocs.com/wshobson/agents)

## 元情報

- https://github.com/wshobson/agents
