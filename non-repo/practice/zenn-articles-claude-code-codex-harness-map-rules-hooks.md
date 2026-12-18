---
title: "【別枠・実践事例】Claude Codeを司令塔にしてCodexを裏で動かす：一人開発のハーネスの組み方（Zenn / qzailabs）"
url: "https://zenn.dev/qzailabs/articles/claude-code-codex-harness-map-rules-hooks"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "ハーネス", "Hooks", "コードレビュー", "GitHub Actions", "Claude Code", "Codex"]
source: "user"
source_name: "Zenn / qzailabs"
added_date: "2026-12-13"
space_id: 162
---

# 【別枠・実践事例】Claude Codeを司令塔にしてCodexを裏で動かす：一人開発のハーネスの組み方（Zenn / qzailabs）

## 概要

一人開発でClaude Code（Opus 5.5）を司令塔にし、実装と調査をCodexに裏で任せるハーネスの組み方を、2026年12月3日時点の設定と実測記録から紹介する実践記事。ハーネスの中身はCLAUDE.mdとスキル、フック15個、Codexを裏で動かす自作スクリプト、分野ごとに分けたセッション、定時タスク。Claude Codeは「頼む→要点を読む→判断する」に絞り、Codexには結果を40行以内の要点ファイルに書かせてコンテキストと使用量を抑える。ルールはファイルに書くだけでなくフックで機械的に守らせ、守れなかった回数を測って直す運用まで含む。

## 要点

- 役割分担: 人が決めるのはお金・自分しかできない操作・外部公開・好み・守る範囲を弱めることの5つだけ。Codexにはコミット・プッシュ・公開をさせず、壊れると困る所の変更はClaude Codeのサブエージェントが書く
- 裏で動かす仕事には監視を付ける: 終わる見込み時刻、ログが10分増えなければ通知、20分増えなければ停止、既定90分または見込みの3倍の上限
- レビューは2段（Codexによる1回目、新しいコンテキストのサブエージェントによる反例探しの2回目）。反例レビューが約16時間にHOLD 8回・GO 0回となった経験から、終わらせ方を「設計の前に実害を測る」「判定は今と比べた損得」「1つの不具合につき2回まで」と決めた
- Stopフックで返事を1回だけ止めて書き直させる: stop_hook_activeがtrueのときは止めないことで無限ループを防ぐ。見込み時刻の書き直し321件のうち約半分はフック側の判定誤りだったことも測って直した
- 本番デプロイは、了承したmainへのプッシュを受けてGitHub Actionsで必須テストが通ったときだけ。手元から本番へは出さない
- セッションは分野ごとに分け、ToDoとファイルでつなぐ。ルールの数字には出どころ・根拠・見直し日を同じ行に書き、測って直す

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/qzailabs/articles/claude-code-codex-harness-map-rules-hooks)
- [関連: 同著者のブラインド比較記事](https://zenn.dev/qzailabs/articles/claude-code-codex-same-task-blind-review)

## 元情報

- https://zenn.dev/qzailabs/articles/claude-code-codex-harness-map-rules-hooks
