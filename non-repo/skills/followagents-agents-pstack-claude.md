---
title: "pstack (multi-harness port)"
url: "https://followagents.com/en/agents/pstack-claude"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "service"
tags: ["ハーネス", "AI駆動開発", "Hooks", "AI Slop", "コードレビュー"]
source: "auto"
source_name: "followagents.com"
added_date: "2026-12-10"
space_id: 141
---

# pstack (multi-harness port)

## 概要

pstackはLauren TanのCursor向けスキルスタックをMichael Denyerが移植したもので、Claude Code、Codex、Pi、GitHub Copilotなど多数のエージェントハーネスで同じワークフローを使えるようにする。入口のpoteto-modeが課題に応じてプレイブックを選び、支援スキルで計画・委譲・レビュー・検証を進める設計が中核である。インストール時にスキル名を変換し、SessionStartフックで誘導することで、実行時のモデル任せの解釈を減らしている。あわせて、並行性や不変条件を対象とする形式検証スキル生成機能も備える。

## 要点

- 入口のpoteto-modeスキルが目標を受け取り、バグ修正・計画・機能開発・リファクタリング・性能・調査・プロトタイプ・PR保守・出荷・長期プロジェクト等のプレイブックを選ぶ
- architect、arena、swarm、how、why、interrogate、unslop等の支援スキルと組み合わせ、計画・委譲・レビュー・検証を行う厳格なワークフローを構成する
- 上流のCursor向けスキル名を実行時にモデルへ対応付けさせず、インストール前に各ハーネス向けへ変換する。対応ランタイムではSessionStartフックがタスクをpoteto-modeへ誘導する
- 導入はnpx open-pstack（Homebrewも可）が担い、PATH上のハーネスを検出して--only、--yes、--dry-run、--listを扱い、Claude Code、Codex、Pi、Copilot等それぞれのネイティブなプラグイン機構へ委譲する。要件としてNode.js 20以降などが挙げられている
- /create-formal-verification-skillはテストでは届きにくい並行性バグや不変条件を対象に、最もリスクの高い性質を検証し、次回エージェントが再実行できるプロジェクトスキルを残す
- サーバやテレメトリはないとされる一方、スキルが読んだセッションのトランスクリプトを含む情報は利用するモデルプロバイダへ送られる点に注意が必要

## リファレンス

- [pstack (multi-harness port) — FollowAgents](https://followagents.com/en/agents/pstack-claude)
- [michael-denyer/pstack-claude — GitHub](https://github.com/michael-denyer/pstack-claude)

## 元情報

- https://followagents.com/en/agents/pstack-claude
