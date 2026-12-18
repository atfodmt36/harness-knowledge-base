---
title: "【別枠・実践事例】Claude Codeで11スキル作ったら、全部ハーネスの構成要素だった（Zenn / ryuka_lucas）"
url: "https://zenn.dev/ryuka_lucas/articles/agent-teams-harness-engineering"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "ハーネスエンジニアリング", "Skills", "Claude Code", "自己改善ループ", "認知負荷"]
source: "user"
source_name: "Zenn / ryuka_lucas"
added_date: "2026-12-01"
space_id: 88
---

# 【別枠・実践事例】Claude Codeで11スキル作ったら、全部ハーネスの構成要素だった（Zenn / ryuka_lucas）

## 概要

Claude Codeで記事を書きながらスキルを11個作ってきた実践者が、後から「ハーネスエンジニアリング」の概念を知り、自分のスキル群がハーネスの5要素（Guard / Context / Tool / Memory / Supervision）を全部カバーしていたと振り返る記事（公開リポジトリなし）。Prompt→Context→Harnessの3時代の包含関係、モデルを変えずにハーネスだけで成功率が大きく変わった外部事例（Hashline、LangChain）も整理され、個人ハーネスを要素ごとに棚卸しする物差しとして使える。

## 要点

- 11スキルの対応表: Guard=settings.jsonの自動承認設定と /red-team、Context=CLAUDE.md・ARCHITECTURE.md・spec・/noteの5フォルダ、Tool=/spec・/plan・/agent-teams・/test-it・/test-e2e等、Memory=MEMORY.md・retro.md、Supervision=/challenge・/code-review・retroループ
- retroループの実測: スキル実行ごとに振り返りを記録して次回に読み込ませることで、E2Eスキルのスコアが55点→70点→75点へ改善したとする
- 独自性として挙げる3点: 設計過程（記事・リサーチ・判断記録）が全部残っていること、フォルダ数をMiller's Law等の認知科学で決めたこと、/challenge（検事・監査官の反証技法）と /red-team（悪意の5段階）という反証の体系化
- 自己診断も含む: 自分のハーネスはGuardが薄く（settings.jsonのみ）、Memoryの自動化（retro.mdは手動記録）も改善余地がある、と要素別に不足を特定している。巨大リポジトリ（ECC、gstack、GSD）との比較表もある

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/ryuka_lucas/articles/agent-teams-harness-engineering)
- [Anthropic: 長時間実行エージェントのためのハーネス設計](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)

## 元情報

- https://zenn.dev/ryuka_lucas/articles/agent-teams-harness-engineering
