---
title: "【実践事例・公開リポジトリなし】本番DBしかない個人アプリで、Claude Codeに時刻表データ更新を任せてみた（Zenn / h1us3h）"
url: "https://zenn.dev/h1us3h/articles/85b292cb275c4f"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "hooks", "PreToolUse", "Stop hook", "permissions", "ガードレール", "Claude Code", "本番保護"]
source: "user"
source_name: "Zenn / h1us3h"
added_date: "2026-12-05"
space_id: 114
---

# 【実践事例・公開リポジトリなし】本番DBしかない個人アプリで、Claude Codeに時刻表データ更新を任せてみた（Zenn / h1us3h）

## 概要

ステージングのない個人アプリ（名古屋市営バスの時刻表アプリ）で、約59万行の本番データを Claude Code に入れ替えさせるために組んだハーネスの実践記録。原則は2つ:「良い状態を書く前に伝える」「合っているかを機械的に確かめる」。CLAUDE.md のお願いに頼らず、止めることは permissions の deny と PreToolUse hook に、伝えることは領域別 CLAUDE.md と skill に、確かめることは共通テストデータと読み取り専用サブエージェントに分担させ、本番反映とパスワード操作だけを人の手に残した。作業途中で「読むだけのつもりの RPC に副作用があった」ことにも気づいており、ハーネス作りがリスクの洗い出し自体になることも示している。

## 要点

- deny だけではシェル経由（cat .env 等）を止められないため、PreToolUse hook（guard-bash.sh）でコマンド文字列も検査。止めるときは「こう書けば通る」（ローカルURLを明示せよ）まで返し、エージェントが自分で直して進める形にした
- hook 導入前に、止めたい／通したいコマンド24ケースで判定を全件確認してから組み込んだ。読み取り専用の supabase db dump --linked は通すなど、通す側の条件をはっきりさせるのが運用の肝
- 二重実装（アプリ側と検証スクリプト側の重複除去ルール）のずれは、共通テストデータ1本を両側のテストで読ませ、Stop hook で「片方だけ変更・テストデータ不変」を検出して止める仕組みで捕まえる
- 差分数千行の判定は、Edit/Write を持たない読み取り専用サブエージェント db-diff-analyst に分離。生成した側に自己採点させない（Anthropic の評価役分離の考え方を個人規模で実装）
- 限界も正直: 文字列判定の hook はコミットメッセージ中の文字列にも誤反応するし、変数経由で意図的に回避されれば防げない。「うっかり本番実行」を止めるのが目的で、悪意への防御ではないと線引きしている

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/h1us3h/articles/85b292cb275c4f)
- [Anthropic: 長時間実行Agentのハーネス設計](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

## 元情報

- https://zenn.dev/h1us3h/articles/85b292cb275c4f
