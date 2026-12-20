---
title: "Graphify-Labs/graphify — コードベースを知識グラフ化するエージェント向けスキル"
url: "https://github.com/Graphify-Labs/graphify"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["知識グラフ", "コンテキスト", "Claude Code", "Codex", "MCP", "スキル", "Stars約16.3万"]
source: "auto"
source_name: "GitHub / Graphify-Labs"
added_date: "2026-12-20"
space_id: 210
---

# Graphify-Labs/graphify — コードベースを知識グラフ化するエージェント向けスキル

## 概要

コードベースとドキュメント、SQLスキーマ、設定、PDFを、問い合わせ可能な知識グラフへ変換するスキル／CLI（Stars約16.3万、2026-12-20時点、Apache-2.0）。コードはtree-sitterのASTでローカルに決定的に解析し（LLM不使用、外部送信なし）、約40言語の呼び出し・import・継承をファイル横断で解決する。各辺にはEXTRACTED（出典に明示）／INFERRED（推論で解決）の信頼タグが付くため、エージェントが根拠と推論を区別して文脈を使える。Claude Code、Cursor、Codex、Gemini CLIなど20以上のアシスタントに対応し、MCP接続も備える。エージェントの認知負荷をgrep反復からグラフ照会へ置き換える文脈基盤である。

## 要点

- 生成物は3点セット: クリック可能なgraph.html、要点をまとめたGRAPH_REPORT.md、再読み込みなしで照会できるgraph.json
- query／path／explainで自然文の質問、2要素間の最短経路、概念の説明をグラフに対して実行でき、経路の信頼度は最も弱いホップで示される
- コード解析はローカル完結でLLMクレジット0。ベンチマークではLOCOMO recall@10で0.497を記録したとされる（リポジトリ記載）
- ADR／RFCや # NOTE: / # WHY: コメントも一級ノードとしてコードと結び付けられ、設計判断の文脈がセッションを越えて再利用できる
- PyPIパッケージ名はgraphifyy（二重y）が公式。類似名パッケージは無関係と明記されている

## リファレンス

- [リポジトリ（Graphify-Labs/graphify）](https://github.com/Graphify-Labs/graphify)
- [公式ドキュメント](https://docs.graphify.com)
- [関連記事: Agent Harness Stack: DeepSeek Harness, ECC & Agent Memory（dev.to）](https://dev.to/ahmadazimi/agent-harness-stack-deepseek-harness-ecc-agent-memory-5fgd)

## 元情報

- https://github.com/Graphify-Labs/graphify
