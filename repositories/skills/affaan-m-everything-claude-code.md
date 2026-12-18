---
title: "affaan-m/ECC（旧 everything-claude-code）— エージェントハーネスのOSを自称する最大級ライブラリ"
url: "https://github.com/affaan-m/everything-claude-code"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["ECC", "Everything Claude Code", "エージェント72", "スキル328", "AgentShield", "継続学習", "マルチハーネス", "Stars約31万"]
source: "user"
source_name: "GitHub / affaan-m（Affaan Mustafa）"
added_date: "2026-11-25"
space_id: 5
---

# affaan-m/ECC（旧 everything-claude-code）— エージェントハーネスのOSを自称する最大級ライブラリ

## 概要

「エージェントハーネス性能最適化システム」を掲げる最大級のライブラリ（Stars約31万、2026-11-25時点、MIT）。計画→テスト→実装→レビュー→検証→記憶→改善のループを一度入れたら終わりにする思想で、エージェント72種、スキル328種、コマンド99種に hooks、ルール、メモリ、継続学習（instincts）、セキュリティスキャン AgentShield までを含む。Claude Codeが本命で、Codex/Qoderはネイティブ、Cursor/OpenCode/Gemini等はアダプタ対応。規模が桁違いに大きい分、全部入りではなく必要な部品を選んで入れるのが前提。

## 要点

- 思想は「コンテキストウィンドウを最適化し、それ以外は永続化せよ」: セッション要約・継続学習・instincts で学びをスキル化して残す
- AgentShield がプロンプト、hooks、MCP設定、権限、シークレット、エージェントファイルをスキャンするセキュリティ層を持つ
- 導入は guided setup（npx ecc-universal setup）でスコープとフックプロファイルを選ぶ。公式チャネル以外からの導入への警告が明記されている
- ハーネス間でコンテキストを共有する設計で、Claude Code/Codex/Cursor等に同じ規律を持ち込める

## リファレンス

- [リポジトリ（現 affaan-m/ECC）](https://github.com/affaan-m/everything-claude-code)
- [公式サイト ecc.tools](https://ecc.tools)

## 元情報

- https://github.com/affaan-m/everything-claude-code
