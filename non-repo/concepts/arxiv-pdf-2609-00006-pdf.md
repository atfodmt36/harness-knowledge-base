---
title: "Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems"
url: "https://arxiv.org/pdf/2609.00006.pdf"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "Hooks", "ガードレール", "MCP"]
source: "auto"
source_name: "arxiv.org"
added_date: "2026-12-01"
space_id: 84
---

# Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems

## 概要

コーディングエージェントを「モデル＋ハーネス」と捉え、ハーネスエンジニアリングをそのランタイムの設計・進化の学問として定義する論文。2026年7月時点の11の実運用ハーネスとメタハーネスOmnigentをソースコードレベルで比較し、標準サブシステム、共通パターン、横断的な観察を整理する。製品間の収束が単なる類似を超えてフック語彙やプラグイン形式の模倣に至り、ポリシーがプロンプトから設定へ移る変化も指摘する。結論として、ハーネスが単なるツールからSDKやマーケットプレイス、ガバナンスを備えたプラットフォームへ転じた過程を示す。

## 要点

- エージェントはモデル＋ハーネスと定義される。ハーネスはLLMを世界につなぐランタイムで、ループ、ツール、コンテキスト管理、安全制御、オーケストレーション、拡張面を担う
- Claude Code、Codex CLI、Gemini CLI、Mistral Vibe、OpenHands、Aider、Mini-SWE-Agent、Hermes、Pi、OpenCode、OpenClawの11製品をソースコードレベルで解剖し、対照としてメタハーネスOmnigentも分析。ハーネスを7つの標準サブシステムに分解し、各々の最小実装と最大実装を示す
- 横断分析から13の観察と29の反復する設計パターンを抽出し、観察されたコードに紐づく18の設計推奨と、そのうち10を実装する90行の最小実行可能ハーネスの雛形を提示する
- 収束が模倣へ進んでいる事例として、CodexがClaude Codeのフック語彙をそのまま採用しセッション・設定のインポーターを同梱したこと、OpenHandsがClaude Codeのプラグイン形式を読むことを挙げる。行動ポリシーもプロンプトの散文から設定ファイルへ移行している
- 2026年上半期にハーネスはツールからプラットフォームへ転じたとするのが論文の主張。インポート可能なSDK化、マーケットプレイス、乗り換えコスト用ツール、企業向けガバナンス層の出現、OpenAI互換エンドポイント背後のモデルとしてのエージェントのアドレス可能性が根拠とされる
- メタハーネスは11のベンダーハーネスを単一API背後で統括し、高コストな部分を再実装しつつ独自部分を裁定する存在として位置づけられる

## リファレンス

- [Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems (arXiv PDF)](https://arxiv.org/pdf/2609.00006.pdf)

## 元情報

- https://arxiv.org/pdf/2609.00006.pdf
