---
title: "モデルによって最適なデザインハーネスは変わる（motogram / Zenn）"
url: "https://zenn.dev/motogram/articles/model-harness-fit"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "モデル×ハーネス", "Unhobbling", "デザインハーネス", "評価", "AI駆動開発"]
source: "auto"
source_name: "Zenn / motogram"
added_date: "2026-12-21"
space_id: 218
---

# モデルによって最適なデザインハーネスは変わる（motogram / Zenn）

## 概要

デザイン・フロントエンド開発を題材に、「あるモデルに有効なハーネスが別のモデルにも最適とは限らない」ことを研究と公式記事で裏づける概念記事。成果はモデル単体ではなくモデル×ハーネス×タスクの相互作用で決まるとし、ハーネスが変わるとモデルの優劣順位自体が逆転したプレプリント（66構成の評価）、モデル進化に合わせてコンテキストリセットやスプリント分割を取り除いたAnthropicの事例、締めすぎがコスト増と解決率低下を招いたUnhobblingの報告を整理する。提案は、守るべき品質基準（モデル非依存レイヤー）と、基準を満たす手順（モデル適応レイヤー）を分けて管理すること。

## 要点

- プレプリント『Finding the Right Fit』では66のモデル×ハーネス構成を3ベンチマークで評価し、Terminal-Bench系でハーネスが変わるとClaudeとGPTの優劣が逆転した。5モデル中4モデルで最適ハーネスがベンチマークごとに変わった
- Anthropicの長時間開発ハーネスはモデル進化とともに軽くなった: Sonnet 4.5で有効だったコンテキストリセットはOpus 4.5で不要になり、Opus 4.6ではスプリント分割を外して評価を終了時レビューへ移した。一方で要求の具体化と難タスクの品質検証は残った
- Unhobblingの実測: 全ツール呼び出しへの別モデルレビューは正確性を上げずコスト約89%増、再確認指示はコスト約23%増、トークン予算6,000の提示は後半の解決率を100%から41%へ下げた（いずれも限定タスクでの報告値）
- 設計提案は2レイヤー分離: デザイン原則・品質基準・承認条件は DESIGN.md 等のモデル非依存レイヤーに固定し、指示の具体性・タスク分割・レビュータイミングはモデル適応レイヤーで可変にする
- ハーネス自体にも評価プロセスが要る: 代表タスクを用意し、構成を1つずつ変えて適合度・人間の修正時間・完了率・コスト・安定性を比較する反復評価ループを回す

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/motogram/articles/model-harness-fit)
- [Anthropic: Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-for-long-running-apps)
- [Anthropic: Unhobbling agent harnesses（claude.com/blog）](https://claude.com/blog/unhobbling-agent-harnesses)

## 元情報

- https://zenn.dev/motogram/articles/model-harness-fit
