---
title: "【実践事例・公開リポジトリなし】Claude CodeとCodex、本番実装を書かせるならどちらか — ブラインド比較でハーネスの振り分けを直した記録（Zenn / qzailabs）"
url: "https://zenn.dev/qzailabs/articles/claude-code-codex-same-task-blind-review"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "Claude Code", "Codex", "ブラインドレビュー", "不変条件", "ハーネス", "振り分け"]
source: "user"
source_name: "Zenn / qzailabs"
added_date: "2026-12-07"
space_id: 126
---

# 【実践事例・公開リポジトリなし】Claude CodeとCodex、本番実装を書かせるならどちらか — ブラインド比較でハーネスの振り分けを直した記録（Zenn / qzailabs）

## 概要

一人で運営する自社サイトと管理画面の本番実装3件を題材に、Claude Code と Codex に同じ依頼で作り直させ、作り手を伏せたレビューと別モデルでの再評価で比べた実践記録。品質は3題中2題で Claude Code が上で、差が出たのは「変えないと決めた約束（不変条件）を守ることが変更の目的そのもの」である変更だった。一方で Codex は約0.7倍の時間で終わり Claude の利用枠も使わない。この結果を受け、著者はハーネス（CLAUDE.md と Skills による仕事の振り分けルール）を「約束が中心の変更だけ Claude Code、それ以外は Codex」に改定した。ツール選定を感覚でなくブラインド比較と再現テストで決め、振り分け基準まで言語化した点が持ち帰りやすい。

## 要点

- 比べ方: 作る前のコミットに戻し、両方に同じ依頼文で git worktree 内で作らせる。作り手を伏せて Codex がレビューし、別の Claude サブエージェントが指摘の真偽と見落としを確かめて10点満点で評価。評価モデルを替えた再評価と、決め手理由の再現テストまで行った
- 結果: テストの待ち方修正は Claude Code 7点・Codex 5点、テスト結果の再利用は Codex 7点・Claude Code 6点、問い合わせ計測の追加は Claude Code 8点・Codex 6.5点。所要時間合計は Codex 37.9分・Claude Code 54.5分
- Codex の弱みは約束外し: 検査そのものをなくす、数えられなかった日を0件と見せる等、「変えない」とした不変条件を外す事例が複数回観測された。環境前提の決めつけ（改行を LF と仮定）もあった
- Claude Code の弱みはテストを足さないことがある点と、時間と利用枠の消費（3件で5時間枠が 9%→24%）
- 改定した振り分けルール（2026-11-23）: 普通の実装は Codex、データ記録・お金・個人情報・テストやデプロイ確認の仕組み自体など約束が中心の変更は Claude Code のサブエージェント。判定の問いは「約束があるか」「1つ外したら全体が役に立たなくなるか」「外れを別仕組みで検知できるか」「急ぎか・枠に余裕があるか」の4つ
- 約束は依頼文に「変えないこと」として明記するとレビューで外れたかを照らせる。どちらの実装もレビュー判定は「直してから取り込む」だったため、多段レビューのルール自体は維持した。比較の弱み（3題・各1回・評価側の同種贔屓の可能性）も著者自身が明記している

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/qzailabs/articles/claude-code-codex-same-task-blind-review)
- [Anthropic: 長時間実行Agentのハーネス設計](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)

## 元情報

- https://zenn.dev/qzailabs/articles/claude-code-codex-same-task-blind-review
