---
title: "Chachamaru127/claude-code-harness — Plan→Work→Reviewの自律サイクルで回す日本発の開発ハーネス"
url: "https://github.com/Chachamaru127/claude-code-harness"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["claude-code-harness", "Plan-Work-Review", "自律実行", "ガードレール", "Hooks", "TDD", "Claude Code", "Stars約0.3万"]
source: "user"
source_name: "GitHub / Chachamaru127"
added_date: "2026-12-16"
space_id: 183
---

# Chachamaru127/claude-code-harness — Plan→Work→Reviewの自律サイクルで回す日本発の開発ハーネス

## 概要

Claude Code専用の開発ハーネス（Stars約3,247、2026-12-16時点、MIT、コミット2,245件・リリース205件と活発）。仕様を spec.md、タスクを Plans.md に正本として置き、/harness-plan（計画）→/harness-work（承認済みタスクの実装と検証）→/harness-review（実装者と分離したレビュー）のサイクルを回す。「AIがコードを書き、人は仕事を管理する」が標語で、完了条件・未知事項・許可が要る操作を計画段階で明示させる。実行hooksに接続したGo製ガードレールエンジンが保護ファイルや main への直接push等を機械的に止める。Claude Codeが正式対応で、Codex CLI、Cursor、Grokにも対応経路がある。

## 要点

- 中核は5つの動詞スキル（plan/work/review/sync/release）。計画は spec.md と Plans.md にファイルとして残り、人は意図した結果を承認・訂正してから実装に入る
- レビューは実装と分離したレビュアーが担い、重大な所見は完了をブロックする。進捗は Plan Brief／Progress／Acceptance の1画面HTMLで、非エンジニアにも判断材料を見せる
- ガードレールはGo製エンジン（Node.js不要）が hooks 経由で適用: 課金・外部送信・秘密情報読み取り・本番デプロイ・作業コピー外の破壊はランタイムの床として止め、保護ファイルや main 直push、履歴改変も検査する。停止理由はルールと操作を明示する
- TDDが必要なタスクでは失敗するテストを先に示してから実装し、再実行で確認する。大きな仕事は /breezing で複数エージェントへ分割、/harness-loop は上限（既定8サイクル）付き反復で、上限到達は完了ではないと明言する
- 対応範囲を正直に区別する: Claude Code／Codex CLI／Cursor／Grok が supported、OpenCode は internal-compatible、Copilot CLI等は candidate。ツールごとの権限・隔離の差（Cursorには伝統的なファイルシステム隔離がない等）も文書化されている

## リファレンス

- [リポジトリ（Chachamaru127/claude-code-harness）](https://github.com/Chachamaru127/claude-code-harness)

## 元情報

- https://github.com/Chachamaru127/claude-code-harness
