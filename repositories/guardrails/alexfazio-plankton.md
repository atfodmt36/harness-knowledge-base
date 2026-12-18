---
title: "alexfazio/plankton — 編集のたびに整形・Lint・型チェックを強制する書き込み時品質ゲート"
url: "https://github.com/alexfazio/plankton"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["hooks", "Lint", "型チェック", "AI Slop", "Claude Code", "ガードレール", "自動整形", "Stars約380"]
source: "user"
source_name: "GitHub / Alex Fazio"
added_date: "2026-12-01"
space_id: 87
---

# alexfazio/plankton — 編集のたびに整形・Lint・型チェックを強制する書き込み時品質ゲート

## 概要

Claude Codeのhooksを使い、ファイル編集のたびに自動整形とLintを実行する「書き込み時（write-time）」のコード品質強制システム（Stars約380、2026-12-01時点、MIT）。高速なRust系リンタ群で直せるものを直し、残った違反は専用のClaudeサブプロセスが理由を考えて直す3段構成で、コミットやレビューの前に品質を寄せる。AI Slopを「後からレビューで拾う」のではなく「書いた瞬間にエージェントへ返す」設計の実物で、研究プロジェクトとして活発に開発中と明記されている。

## 要点

- 3フェーズが編集ごとに回る: (1)自動整形（ruff、shfmt、biome、taplo、markdownlint）、(2)20超のリンタから残違反を構造化JSONで収集、(3)専用Claudeサブプロセスが残りを修正。エージェントはチェックを通るまで先へ進めない
- 強制範囲はスタイル（整形・import順・命名・docstring）だけでなく正しさまで: 型エラー（ty）、未使用コード（vulture、Knip）、セキュリティ（bandit、Semgrep）、重複コード（jscpd）、ShellCheck、hadolint等
- ガードレール側の工夫: リンタ設定ファイル自体を PreToolUse で改変から守る（エージェントがルールを緩めて通す抜け道を塞ぐ）。問題の複雑さに応じてモデルを使い分けるルーティングもある
- 注意点も明記: 未文書化のClaude Code内部仕様に依存するため自動更新を止める運用が推奨され、Windowsは非対応（WSL2前提）。既存コードベースでは編集したファイルの既存違反も対象になる

## リファレンス

- [リポジトリ（alexfazio/plankton）](https://github.com/alexfazio/plankton)

## 元情報

- https://github.com/alexfazio/plankton
