---
title: "modu-ai/moai-adk — 計画→実装→実検証→独立レビュー→着地を1スキルで回すClaude Code用ADK（MoAI）"
url: "https://github.com/modu-ai/moai-adk"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["Claude Code", "仕様駆動開発", "テスト駆動開発", "コードレビュー", "git worktree", "Hooks", "並行実行", "Stars約1,300"]
source: "auto"
source_name: "GitHub / modu-ai"
added_date: "2026-12-31"
space_id: 284
---

# modu-ai/moai-adk — 計画→実装→実検証→独立レビュー→着地を1スキルで回すClaude Code用ADK（MoAI）

## 概要

Claude Codeの中で、読み取り→計画→実装→実検証→監査→同期という1つのワークフローを単一の `moai` スキルで回すエージェント開発キット（Stars約1,300、Forks約226、2026-12-31時点、Apache-2.0）。v4はRust製の単一バイナリでmacOS／Linux／Windowsに対応する。作業台帳はローカルカード（`moai card`）で、1カード＝1セッションが自分のgit worktreeで実装し、書き込み範囲は書き込みごとに検査される。`moai check affected` はその変更が壊しうるテスト・スキャン・整形・lintを選んで実行し、実行しなかったチェックは `not_run` と記録され「合格」とは扱われない。危険な変更（削除、権限、ゲート等）は、書いた本人でない別セッションがその正確なheadにPASSを出すまで着地できない独立レビューが必須になる。書き込み系コマンドは「書かずにdigestだけ出す -plan」と対になっており、フック集合や状態変更には巻き戻し手段が用意される。検証の実在性とレビューの独立性を仕組みで担保するハーネス設計の実物である。

## 要点

- NeXT-Flow: 並行セッションは各worktreeで作業し、統合ブランチへの着地は一度だけ安全に行う（Work in parallel. Land once.）
- 検証の虚偽防止: チェックはコマンドが実際に走り出力が読まれたときだけ合格扱い。未実行は not_run と記録される
- 独立レビュー: 危険な変更は著者以外のセッションが正確なheadコミットにPASSを出すまで着地不可。低リスク変更はカードチェック合格で着地
- 書き込み範囲の事前検査、-plan/-apply の対コマンド、フックや状態変更の巻き戻しなど、ガードレールがCLIの設計に組み込まれている

## リファレンス

- [リポジトリ（modu-ai/moai-adk）](https://github.com/modu-ai/moai-adk)
- [ドキュメントサイト](https://adk.mo.ai.kr)

## 元情報

- https://github.com/modu-ai/moai-adk
