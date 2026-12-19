---
title: "【概念】ハーネスエンジニアリングとは？Claude Code・Codexの設定5つ｜バイテックBLOG"
url: "https://bytech.jp/blog/harness-engineering/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "ハーネスエンジニアリング", "Claude Code", "Codex", "Hooks", "ガイドとセンサー", "日本語解説"]
source: "auto"
source_name: "バイテックBLOG（bytech.jp）"
added_date: "2026-12-19"
space_id: 206
---

# 【概念】ハーネスエンジニアリングとは？Claude Code・Codexの設定5つ｜バイテックBLOG

## 概要

2026年12月17日時点の公式情報をもとに、ハーネスエンジニアリングの意味と実践を日本語で体系的に解説した入門記事。「Agent = Model + Harness」の整理から、プロンプト／コンテキスト／ハーネスの3層の違い、Böckeler氏の「ガイド（動く前に方向を示す）」と「センサー（動いた後に確かめる）」の分類を押さえた上で、Claude Codeの設定5つ（CLAUDE.md、Skills、Hooks、サブエージェント、テストと検証のループ）とCodexとの対応表、個人開発向けの具体例3つ、失敗例と対処法までを公式仕様に沿って示す。日本語の入口資料として新規導入者への共有に使える。

## 要点

- 定義: ハーネスエンジニアリングはモデルの外側（ルール・ツール・権限・検証・フィードバック）を設計し成果を安定させる手法。注目されたきっかけはOpenAIの2026年2月11日の記事で、人の仕事は「環境を設計し、意図を伝え、フィードバックの仕組みを作ること」へ移ったとされる
- 3層の違いは手を入れる範囲の広さ: プロンプト=1回の指示文、コンテキスト=モデルに渡す情報全体、ハーネス=エージェントが動く環境全体。ループエンジニアリングはハーネスの1つ上の階に位置づけられ、まずハーネスを整えてから進む順序が現実的とされる
- 構成要素はガイドとセンサーの2種: ガイドだけでは確かめられないルールが増え、センサーだけでは同じ間違いを繰り返す。センサーは機械的（テスト・lint・型チェック、速く毎回同じ）とAI（レビュー・採点、意味は判断できるがぶれる）に分かれ、毎回走らせる確認は機械的に寄せる
- Claude Codeの5設定はガイドからセンサーへ役割が移る並び: CLAUDE.md（200行未満が公式推奨、一部フォルダ向けは .claude/rules/ に paths 指定で分離）→ Skills（descriptionで自動読み込み、危険な手順は disable-model-invocation）→ Hooks（PreToolUseは終了コード2で操作を止められる）→ サブエージェント（作る役と確かめる役の分離）→ テストと検証のループ
- Codexとの対応: ルールはAGENTS.md（目次として短く、合計上限は既定32KiB）、スキルは .agents/skills、フックは .codex/hooks.json 等、サブエージェントは .codex/agents のTOML。Claude CodeはCLAUDE.mdがない場合AGENTS.mdを読むため、ルールの一本化も可能とされる
- 失敗例への対処を含め、部品は一度に全部足さず1つずつ足して効果を確かめる進め方を推奨。長時間タスクには機能一覧JSON・進捗メモ・起動スクリプトといったAnthropicの長時間実行ハーネスの部品が具体例として挙げられている

## リファレンス

- [原典（バイテックBLOG）](https://bytech.jp/blog/harness-engineering/)
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)
- [Anthropic: 長時間実行Agentのハーネス設計](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

## 元情報

- https://bytech.jp/blog/harness-engineering/
