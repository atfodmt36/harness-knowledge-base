---
title: "【別枠・概念】エージェントのためのコンテキストエンジニアリング（Anthropic）"
url: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "概念", "Anthropic", "context engineering", "context rot", "just-in-time", "compaction"]
source: "user"
source_name: "Anthropic Engineering 公式"
added_date: "2026-11-25"
space_id: 24
---

# 【別枠・概念】エージェントのためのコンテキストエンジニアリング（Anthropic）

## 概要

プロンプトエンジニアリングの次の段階として、推論時に何をコンテキストへ入れるかを設計する「コンテキストエンジニアリング」の考え方を整理した Anthropic 公式記事。コンテキストは有限資源で、トークンが増えるほど想起精度が落ちる context rot が全モデルに起きるため、目標は「望む結果の可能性を最大化する、最小の高信号トークン集合」を見つけること。システムプロンプトの高度、ツールの設計、just-in-time 取得、compaction、構造化メモ、多エージェント化までを一つの枠で扱う。リポジトリではなく概念記事のため別枠に収録。

## 要点

- システムプロンプトは高度が要: 硬直した複雑なロジックの埋め込みと、曖昧な高レベル指針の両極を避け、具体性と柔軟なヒューリスティクスのバランスを取る。最小構成から始めて失敗モードを見て足す
- ツールは機能の重なりをなくし、人が見てどれを使うか断言できない道具集合はエージェントにも判断できない。最小の道具集合が保守と文脈の剪定にも効く
- just-in-time 取得: 全データを事前に詰めず、パスやクエリ等の軽い参照だけを持ち、実行時に道具で読み込む。ファイル階層や命名や更新時刻自体が信号になる（漸進的開示）
- 長時間タスクへの3技術: compaction（上限近くで要約して新しい文脈で再開）、構造化メモ（文脈外へのノート）、マルチエージェント（専門分担と文脈の分離）
- 例示はエッジケースの羅列ではなく、多様で正準な例を少数に絞る

## リファレンス

- [原典（Anthropic Engineering）](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [関連: 長時間実行エージェントのハーネス設計（Anthropic）](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

## 元情報

- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
