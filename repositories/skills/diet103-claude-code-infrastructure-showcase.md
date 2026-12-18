---
title: "diet103/claude-code-infrastructure-showcase — hookでスキルを自動発火させる本番実績インフラ集"
url: "https://github.com/diet103/claude-code-infrastructure-showcase"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Claude Code", "Hooks", "スキル自動発火", "skill-rules.json", "段階的開示", "Codex", "Stars約1.0万"]
source: "user"
source_name: "GitHub / diet103"
added_date: "2026-12-09"
space_id: 139
---

# diet103/claude-code-infrastructure-showcase — hookでスキルを自動発火させる本番実績インフラ集

## 概要

TypeScriptマイクロサービス6本・5万行超の本番運用6か月から抽出した、Claude Code向けインフラのリファレンス集（Stars 10,061、2026-12-09時点、MIT）。核は「スキルは置いただけでは発火しない」問題への答えで、UserPromptSubmit hookがプロンプトとファイル文脈をskill-rules.jsonと照合し、関連スキルを自動で提案・必須化する。v2.0ではAI分類（Gemini/OpenAI/Anthropic/Ollama、失敗時は正規表現へ自動フォールバック）も選べる。スキル4種・hook 9種・エージェント8種・スラッシュコマンド4種を同梱し、setup.tsウィザードが技術スタック検出と8項目のヘルスチェックまで行う。WindowsではhookがbashスクリプトのためWSL2が必要。

## 要点

- スキル自動発火: UserPromptSubmit hook＋skill-rules.jsonで、プロンプトのキーワードとファイルパスから関連スキルを提案し、必須スキルは編集をブロックして先に発火させる
- 500行ルールと段階的開示: SKILL.mdは500行未満に保ち、詳細はresources/へ分けて必要時にだけ読ませ、コンテキスト膨張を防ぐ
- AI分類は任意の上乗せ: 既定は正規表現のみ（無料・オフライン）。AIモードでも失敗時は正規表現へ落ちる設計で、hookが壊れて作業が止まる事態を避ける
- 導入の自己検証: setup.tsがコピー・スタック検出・hook依存導入の後に8項目のヘルスチェックを実行し、失敗には直し方のコマンドまで返す
- アプリではなくコピーして使う参照ライブラリという位置付け。Codex向けの .codex / .agents 構成も同梱する

## リファレンス

- [リポジトリ](https://github.com/diet103/claude-code-infrastructure-showcase)

## 元情報

- https://github.com/diet103/claude-code-infrastructure-showcase
