---
title: "evilmartians/lefthook — Gitフックとエージェントhooksを1つのYAMLで束ねるフックマネージャ"
url: "https://github.com/evilmartians/lefthook"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Lefthook", "gitフック", "Hooks", "ガードレール", "pre-commit", "Lint", "型チェック", "Stars約0.9万"]
source: "user"
source_name: "GitHub / Evil Martians"
added_date: "2026-12-15"
space_id: 175
---

# evilmartians/lefthook — Gitフックとエージェントhooksを1つのYAMLで束ねるフックマネージャ

## 概要

Evil Martians製のGitフックマネージャ（Stars約9,100、2026-12-15時点、MIT、Go製の単一バイナリで依存なし）。lefthook.yml 1ファイルで pre-commit / pre-push 等の検査（lint、整形、型チェック、テスト）を並列実行し、人間とエージェントのどちらが書いたコードにも同じ規約を強制できる。v2系では beta の ai: ブロックにより、同じフック定義を Claude Code / Cursor / Codex / Copilot のエージェントイベント（Stop等）にも接続でき、コミット前にエージェント自身へ検査を走らせる設計が可能になった。playbookの重点テーマ「gitフックとエージェントhooksの橋渡し」の代表部品。

## 要点

- 単一の依存なしGoバイナリ。lefthook.yml を読み直すため設定変更後の再インストールが不要で、ジョブの並列実行・glob/正規表現フィルタ・タグ制御を備える
- ai: ブロック（beta）で Claude Code / Cursor / Codex / Copilot のイベントに同じ検査を接続し、lefthook install が各ツールの設定ファイルを生成する。エージェントがコミットせず停止しても Stop イベントで検査が走る
- 実践記事の構成例: commit時に5検査・push時に2検査を割り当て、同じチェックをエージェント側にも流用。CIには公式Actionがないためバイナリを入れて明示的に呼ぶ
- AI Slop対策としての位置づけ: プロンプトで頼むのではなく、整形・lint・型チェックをフックで機械的に強制し、誰（何）が書いても同じゲートを通す

## リファレンス

- [リポジトリ（evilmartians/lefthook）](https://github.com/evilmartians/lefthook)
- [公式ドキュメント（lefthook.dev）](https://lefthook.dev)
- [実践記事: Beyond Prompts — Enforcing Repository Rules With Git Hooks（dev.to）](https://dev.to/u11d/beyond-prompts-enforcing-repository-rules-with-git-hooks-a6k)

## 元情報

- https://github.com/evilmartians/lefthook
