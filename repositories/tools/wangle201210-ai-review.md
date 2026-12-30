---
title: "wangle201210/ai-review"
url: "https://github.com/wangle201210/ai-review"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["コードレビュー", "CI/CD", "GitHub Actions", "AI駆動開発", "Claude Code", "Codex"]
source: "auto"
source_name: "github.com"
added_date: "2026-12-30"
space_id: 274
---

# wangle201210/ai-review

## 概要

AI駆動の自動コードレビューツールで、CI/CDに組み込んでGitHub Pull RequestとGitLab Merge Requestを自動レビューできる。Claude Code CLIを自律エージェントとして使う逐行のインラインレビューと、Anthropic Messages APIによる構造化サマリーレビューの二層構成を取る。加えて、本機のCodex CLIを保護付きHTTPインターフェースとして公開し、Lark群ロボット経由で告警分析・修正・MRフローにつなげる機能も備える。

## 要点

- GitHub Actionsではpull_requestのopened/synchronizeで起動し、コンテナイメージiwangle/ai-review:latestでai-review run-inlineを実行する例が示される。タイトルに[skip-review]を含むPRは対象外にできる
- 二層レビュー：Claude Code CLIがリポジトリ文脈を探索しdiffを分析して具体行へインラインコメントと修正提案を投稿し、別途Messages APIが概要・重要変更・問題・提案の構造化サマリーを全体コメントとして投稿する
- コマンドはrun（両方）、run-inline（逐行のみ）、run-summary（サマリーのみ）と分離され、CIの目的やコストに応じて深さを選べる
- LLM__MODEL／LLM__API_URL／LLM__API_TOKENは環境変数で差し替え可能で、Anthropicプロトコル互換の他モデルサービスにも置換できると明記される。ビルドにはGo 1.24+とClaude Code CLIが必要
- serve-codexは本機Codex CLIを保護付きHTTPで公開しsession_idで履歴セッションを継続する。serve-lark-codexはLark長接続で@メンションを受け、ルートメッセージIDでsession_idを保持して同一スレッドの文脈を継続し、デフォルト5 workerで異なるスレッドは並行・同一スレッドは直列処理する
- レビュー方針として今回の変更で新規に追加・露呈・悪化した問題を重点報告し、必要時のみ定向検証を行いデフォルトで全量テストは実行しない旨が示される

## リファレンス

- [wangle201210/ai-review (GitHub)](https://github.com/wangle201210/ai-review)
- [Claude Code ドキュメント](https://docs.anthropic.com/en/docs/claude-code)
- [Anthropic Console](https://console.anthropic.com/)

## 元情報

- https://github.com/wangle201210/ai-review
