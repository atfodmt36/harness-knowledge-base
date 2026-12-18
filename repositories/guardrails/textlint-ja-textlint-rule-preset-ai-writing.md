---
title: "textlint-ja/textlint-rule-preset-ai-writing — AIっぽい日本語を機械検出する textlint プリセット"
url: "https://github.com/textlint-ja/textlint-rule-preset-ai-writing"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["日本語", "可読性", "textlint", "Lint", "AI Slop対策", "MCP", "機械検出", "Stars約1,165"]
source: "user"
source_name: "GitHub / textlint-ja（作者 azu）"
added_date: "2026-12-02"
space_id: 92
---

# textlint-ja/textlint-rule-preset-ai-writing — AIっぽい日本語を機械検出する textlint プリセット

## 概要

AIが生成した日本語によく見られる記述パターンを機械的に検出し、より自然な日本語表現を促す textlint ルールプリセット（Stars約1,165、2026-12-02時点、MIT、作者は textlint 本体の作者 azu）。設計原則は「表現を縛るのではなく、構造を縛る」ことで、語彙のブラックリストではなく、機械的なリスト書式・誇張表現・強調パターン・英語式のコロン継続といった構造的な癖を対象にする。textlint を MCP サーバとして起動すると Claude Code や VS Code Copilot と連携でき、「AIが書く→機械が検査する→AIが直す」というフィードバックループを日本語の文章品質にそのまま適用できる。日本語の可読性テーマにおける機械検出側の標準部品。

## 要点

- 収録ルールは5つ: no-ai-list-formatting（太字ラベル＋コロンや絵文字で始まる機械的リスト）、no-ai-hype-expressions（「革命的」「ゲームチェンジャー」等の誇張・ハイプ表現）、no-ai-emphasis-patterns（過剰な太字強調）、no-ai-colon-continuation（述語で終わる文＋コロンの後にブロックが続く英語式パターン。形態素解析 kuromojin で文末が述語かどうかを判定し、名詞止めは許可）、ai-tech-writing-guideline（テクニカルライティングの7Csに基づく簡潔性・明確性・具体性などの改善提案）
- MCPサーバ利用が公式に想定されている: npx textlint --mcp（textlint v14.8.0以降）で Claude Code 等と連携し、生成→検査→修正のループを回せる
- 各ルールに allows オプション（文字列・正規表現）があり、プロジェクト固有の許可パターンを逃がせる。ルール単位の無効化オプションも細かく用意されている
- バージョニング方針が明示されている: ルール修正は patch 扱いだが検出精度向上でエラー数が増えることがあるため、ロックファイルでの固定が推奨されている
- 推奨構成は textlint-rule-preset-ja-technical-writing（確実な問題の修正）と本プリセットの ai-tech-writing-guideline を severity=info の提案として組み合わせる形

## リファレンス

- [リポジトリ（textlint-ja/textlint-rule-preset-ai-writing）](https://github.com/textlint-ja/textlint-rule-preset-ai-writing)

## 元情報

- https://github.com/textlint-ja/textlint-rule-preset-ai-writing
