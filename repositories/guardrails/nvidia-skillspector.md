---
title: "NVIDIA/SkillSpector — エージェントスキル導入前のセキュリティスキャナ"
url: "https://github.com/NVIDIA/SkillSpector"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["ガードレール", "セキュリティ", "Agent Skills", "NVIDIA", "プロンプトインジェクション", "サプライチェーン", "CI/CD", "Stars約2.8万"]
source: "user"
source_name: "GitHub / NVIDIA"
added_date: "2026-11-26"
space_id: 56
---

# NVIDIA/SkillSpector — エージェントスキル導入前のセキュリティスキャナ

## 概要

NVIDIA公式の、AIエージェントスキル専用セキュリティスキャナ（Stars約2.8万、2026-11-26時点、Apache-2.0）。スキルは暗黙の信頼で実行され審査が弱いという問題に対し、導入前にプロンプトインジェクション、データ持ち出し、権限昇格、サプライチェーン等の悪性パターンを検出する。根拠として、分析した31,132スキルのうち26.1%に脆弱性、5.2%に悪性の疑いがあったという調査が示される。静的解析と任意のLLM意味解析の2段構成で、0〜100のリスクスコアと推奨を返し、SARIF出力でCI/CDのゲートにも組み込める。NVIDIA Verified Skillsパイプライン（スキャン・評価・署名して公開）の一部であり、姉妹プロジェクトSkillEvaluatorがスキルの有効性評価を担う。

## 要点

- 検出は71パターン・17カテゴリ: プロンプトインジェクション、拒否回避、データ持ち出し、権限昇格、サプライチェーン、過剰な自律性、メモリ汚染、ツール誤用、MCPの最小権限違反・ツール汚染など
- 入力はGitリポジトリ、URL、zip、ディレクトリ、単一ファイルに対応。取り込み上限を超えるとfail-closedで止まる設計
- ベースライン機能で既知の指摘を抑制し、再スキャンでは新規の指摘だけを表面化できる。終了コードと機械可読出力（JSON/Markdown/SARIF）でCIゲートに組み込める
- SC4はOSV.devと照合して依存関係の既知脆弱性を引く。オフラインスナップショットも用意される
- 使い方: pip install skillspector、または uv tool install。MCPサーバとしても動かせ、エージェントセッション内からスキャンできる拡張もある

## リファレンス

- [リポジトリ（NVIDIA/SkillSpector）](https://github.com/NVIDIA/SkillSpector)
- [姉妹プロジェクト: NVIDIA/SkillEvaluator（スキルの有効性評価）](https://github.com/NVIDIA/SkillEvaluator)
- [紹介記事: Four Agent Harness Repos. Four Tech Giants. One Week.（dev.to）](https://dev.to/max_quimby/four-agent-harness-repos-four-tech-giants-one-week-1e8i)

## 元情報

- https://github.com/NVIDIA/SkillSpector
