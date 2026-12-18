---
title: "【別枠・実践】Claude Code hooksでAIエージェントの暴走を“仕組み”で止める5レシピ（Qiita）"
url: "https://qiita.com/akira_papa_AI/items/b3a5f0aff88c353b75ef"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践", "Hooks", "ガードレール", "Claude Code", "pre-commit", "AI Slop防止", "可読性"]
source: "user"
source_name: "Qiita / akira_papa_AI"
added_date: "2026-11-25"
space_id: 42
---

# 【別枠・実践】Claude Code hooksでAIエージェントの暴走を“仕組み”で止める5レシピ（Qiita）

## 概要

Claude Code の hooks を「実行の瞬間に必ず走る見張り番」と位置づけ、コピペで動く5レシピ（危険コマンド遮断、自動整形、保護ファイル、テスト強制ほか）と、exit code の罠までを解説した実践記事。背骨は役割分担で、「何を守るか」を決めるのは人間、「毎回それを実行する」のは決定的なシェル、AI を番人そのものにしない。守るタイミングは3層（hooks＝編集・実行の瞬間、git pre-commit＝コミットの瞬間、CI＝PRの瞬間）に分け、1枚の完璧な壁ではなく向きの違う柵を重ねる設計を勧める。ブロック時は理由を stderr でエージェントに返すことで、単なる拒否ではなく軌道修正の材料になる。

## 要点

- なぜ CLAUDE.md に書いても守られないか: 指示は確率的にしか効かない。フックは実行の瞬間を物理的に囲うので、AI が言うことを聞かない前提で設計できる
- PreToolUse の exit 2 がブロックの合図。rm -rf、git push --force、curl | sh などを遮断し、理由を返すとエージェントは別の手を考え直す
- PostToolUse は止められない代わりに直させる場所: 編集直後の自動整形と lint で、汚れたコードがコミットや PR に進む前に可読性を揃える（AI Slop の発生源で止める）
- チーム展開の要点: ルールは .claude/settings.json に入れてコミットし、新メンバーの環境でも同じ番人が最初から立つ状態にする。併せてフックの軽量化（ハングや重い処理は体験を壊す）と、信頼できない設定のレビュー必須、という注意も押さえる

## リファレンス

- [原典（Qiita記事）](https://qiita.com/akira_papa_AI/items/b3a5f0aff88c353b75ef)
- [ハンズオン: hooks で自動チェックを仕込む（Zenn）](https://zenn.dev/akinori901/articles/20260901-00mti530)
- [実装リファレンス: claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery)

## 元情報

- https://qiita.com/akira_papa_AI/items/b3a5f0aff88c353b75ef
