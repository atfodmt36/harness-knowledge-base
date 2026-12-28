---
title: "KnowifyLab/Understand-Anything — コードベースを対話型知識グラフ化するマルチエージェントプラグイン"
url: "https://github.com/KnowifyLab/Understand-Anything"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["コード理解", "知識グラフ", "Claude Code", "Codex", "マルチエージェント", "認知負荷", "Stars約9.8万"]
source: "auto"
source_name: "GitHub / KnowifyLab"
added_date: "2026-12-28"
space_id: 262
---

# KnowifyLab/Understand-Anything — コードベースを対話型知識グラフ化するマルチエージェントプラグイン

## 概要

任意のコードベースを、探索・検索・質問ができる対話型の知識グラフに変換するプラグイン（Stars約9.8万、Forks約8,300、2026-12-28時点、MIT、TypeScript製）。マルチエージェントパイプラインがプロジェクトを走査してファイル・関数・クラス・依存関係を抽出し、.ua/knowledge-graph.json として保存する。Tree-sitterとLLMのハイブリッド解析で構造と意味を組み合わせ、ダッシュボードではアーキテクチャ層別の可視化、差分の影響分析、依存順のガイドツアーを提供する。Claude Code、Codex、Cursor、Copilot、Gemini CLI等に対応し、レガシーコードの理解とエージェントへの文脈供給というハーネスの文脈層を担う部品である。

## 要点

- /understand で全ファイル・関数・クラス・依存を知識グラフ化し、再実行時は変更ファイルだけを増分解析する。post-commit hookによる自動更新（--auto-update）も可能
- 差分影響分析（/understand-diff）でコミット前に変更の波及範囲を確認でき、レビュー負荷と認知負荷を下げるセンサーとして働く
- 業務ドメイン視点（ドメイン／フロー／ステップ）への変換や、Karpathy型LLM Wikiの知識グラフ化（/understand-knowledge）にも対応する
- インストールはClaude Codeのプラグインマーケットプレイス、またはCodex等向けのワンラインインストーラ。日本語を含む多言語でノード要約とUIを生成できる

## リファレンス

- [リポジトリ（KnowifyLab/Understand-Anything）](https://github.com/KnowifyLab/Understand-Anything)
- [公式サイト・ライブデモ](https://understand-anything.com)

## 元情報

- https://github.com/KnowifyLab/Understand-Anything
