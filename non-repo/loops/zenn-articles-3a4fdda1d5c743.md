---
title: "Claude Code Hooks×Routines×Workflow — 自動化3層で組む開発自動化パイプライン（Zenn）"
url: "https://zenn.dev/0h_n0/articles/3a4fdda1d5c743"
category: "ループ・自律実行"
category_slug: "loops"
frame: "non-repo"
kind: "practice"
tags: ["Hooks", "Claude Code", "ガードレール", "自動フォーマット", "Routines", "自律実行"]
source: "user"
source_name: "Zenn / 0h_n0"
added_date: "2026-11-25"
space_id: 51
---

# Claude Code Hooks×Routines×Workflow — 自動化3層で組む開発自動化パイプライン（Zenn）

## 概要

Claude Code の自動化を Hooks（セッション内の決定論的ガードレール）、Routines（クラウド上の定期・イベント駆動実行）、Dynamic Workflows（マルチエージェントのオーケストレーション）の3層に整理し、使い分けの判断基準と組み合わせ方を実装例付きで解説する記事。hooks については「何があっても必ず実行される決定論的なルール」と定義し、多くのプロジェクトでは hooks だけで十分な自動化が実現できると結論づける。

## 要点

- hooks の実装パターン3本: PostToolUse で拡張子ごとにフォーマッタを振り分ける多言語の自動整形（フォーマッタ未導入の言語でも exit 0 で落とさない）、PreToolUse で rm -rf / や DROP TABLE を判定して exit 2 で遮断、SessionStart で Node / uv / .env の有無といった環境チェック結果を注入
- フックタイプは command / http / mcp_tool / prompt / agent の5種。prompt 型は小型モデルを呼ぶぶんレイテンシが増えるため、パターンマッチで足りる場所では command 型を優先する
- ハマりポイント: hooks の command 内でシングルクォートを使うと JSON 解析エラーになる。ダブルクォートでエスケープするか、外部スクリプトファイルを呼び出す形にする
- 3層の判断基準: ローカルの整形・コマンドガード・通知は Hooks、PRレビューや夜間バッチのような「PCを閉じても動く」処理は Routines、1つのコンテキストに収まらない大規模な監査や移行は Workflows。全部入りを目指さず、まず Hooks から始めるのが現実的とされる

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/0h_n0/articles/3a4fdda1d5c743)
- [関連: Claude Code 公式 hooks ガイド](https://code.claude.com/docs/en/hooks-guide)

## 元情報

- https://zenn.dev/0h_n0/articles/3a4fdda1d5c743
