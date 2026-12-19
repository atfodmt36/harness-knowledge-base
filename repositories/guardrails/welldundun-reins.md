---
title: "WellDunDun/reins — トレースから学ぶ証拠駆動ハーネス検査CLI"
url: "https://github.com/WellDunDun/reins"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Reins", "harness-doctor", "prose-to-lint", "トレースマイニング", "AGENTS.md", "Hooks", "ガードレール", "Stars約9"]
source: "auto"
source_name: "GitHub / WellDunDun（Daniel Petro）"
added_date: "2026-12-19"
space_id: 205
---

# WellDunDun/reins — トレースから学ぶ証拠駆動ハーネス検査CLI

## 概要

Claude CodeとCodexの実セッショントレースから再発する失敗を掘り出し、ハーネスの改善先を決める証拠駆動のハーネスエンジニアリングCLI（Stars約9、2026-12-19時点、MIT、ランタイム依存ゼロ）。v2（2026年12月）では静的なドキュメントツリー生成と0〜24の成熟度スコアを廃止し、代わりに「機械的に強制できる散文ルールをAGENTS.mdから検出してlint・型・hooksへ移す監査（prose-to-lint）」と「ローカルトレースのマイニングで検証済みの再発失敗だけを抽出する」2つのループに絞った。pstackの「構造で直せるものは散文で書くな」という規律を、実トレースの証拠で運用する道具。

## 要点

- reins doctor: AGENTS.md/CLAUDE.mdのリンク切れ・常時読み込み量の予算・CLAUDE.mdとAGENTS.mdの整合を検査し、lint設定や高速なテスト＋型チェックの背圧、hooks、CIゲート、MCP肥大（10超で警告）といった機械的強制の有無も確認する
- prose-to-lint監査: インポート禁止、any/console.log禁止、整形ルールなど機械的に強制できる散文を行単位で検出し、既にlintやhooksで有効なルールの重複記述も指摘する。置き換えた散文は削除するのが原則
- reins traces: ローカルのClaude Code（~/.claude/projects）とCodex（~/.codex/sessions）のトレースを走査し、ワークツリーを正規リポジトリへ集約。5分以内のリトライ集中を潰し、回復の証拠があるものだけを残し、2セッション以上で同じ修正が確認できたものだけを verified として SKILL.md へ書き出せる
- 構造的強制の梯子: (1) lint-or-type（型・lintで表現し、違反で落ちることを証明してから散文を消す）→ (2) hook-or-script（PreToolUse/PostToolUse/gitフックやチェックスクリプト）→ (3) agents-md（機械化できない判断だけを1行）→ (4) local-recall（マシン固有の癖はAGENTS.mdに入れず recall/MCP で都度引く）
- 構成は3層: CLI実行面（ゼロ依存・決定的JSON出力）、スキル制御面（いつdoctor/traces/recallを呼ぶかを教える）、人間のステアリング面。reins recall はBM25で過去の修正を50ms未満で引き、reins mcp はローカルMCPサーバとして提供する
- v1の教訓が明記されている: 静的ドキュメントツリーと成熟度スコアは新しいモデルには不要どころか害になり得た。ETHチューリッヒのAGENTS.md評価（LLM生成の文脈ファイルが成功率を下げコストを2割増やす）への反論と同意も含め、根拠をリポジトリに残している

## リファレンス

- [リポジトリ（WellDunDun/reins）](https://github.com/WellDunDun/reins)
- [解説記事: Reins v2 — Evidence-Driven Harness Engineering from Claude Code and Codex Traces（Daniel Petro）](https://danielpetro.dev/blog/reins-v2-why-we-cut-our-harness-scaffolding-and-moved-to-traces/)

## 元情報

- https://github.com/WellDunDun/reins
