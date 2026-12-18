---
title: "nnguyenquangg/harness-engineering-kit — OpenSpec土台の仕様先行・3レビュアー・証拠付きドラフトPRキット"
url: "https://github.com/nnguyenquangg/harness-engineering-kit"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["ハーネスエンジニアリング", "仕様駆動開発", "E2Eテスト", "コードレビュー", "Claude Code", "OpenSpec", "Stars約25"]
source: "user"
source_name: "GitHub / nnguyenquangg"
added_date: "2026-12-17"
space_id: 193
---

# nnguyenquangg/harness-engineering-kit — OpenSpec土台の仕様先行・3レビュアー・証拠付きドラフトPRキット

## 概要

Claude Code向けハーネスエンジニアリング設定の公開部分（Stars約25、2026-12-17時点、MIT）。OpenSpecを土台に、平文のタスクから仕様（GIVEN/WHEN/THEN）を作り、失敗テスト→最小変更→独立仕様レビューの反復、lint・単体・E2E・実API呼び出し・PlaywrightによるUIウォークスルーでの検証を経て、仕様・検査結果・スクリーンショット・判定を添えたドラフトPRまでを作る。文脈はコードリポジトリの外に階層化したハーネス（global/layers/clients/projects）として保持し、Claude Codeの @imports で読み込むテンプレートも同梱する。マージやデフォルトブランチへのpushは決して自動で行わない。

## 要点

- 仕様が先: 1ファイルの判断不要な編集以外はコードより先に仕様を置き、完了の定義は「利用者や呼び出し側で結果を観測できたこと」であって自前の単体テストではない
- 検証は実物で: APIの書き込みはAPIで読み戻し、UIはPlaywrightで実際にクリックし、全スクリーンショットを review.md に記録する
- レビューは変更の面で調整: diffは常時、セキュリティと境界ケースは面に応じて、高リスク面では3レビュアー全員を並行実行し、修正時は該当領域のレビュアーだけを再実行
- テストを弱めて緑にしない、期待値は仕様から取る、同じ失敗が3回続いたら当てずっぽうの修正ではなく diagnose に切り替える、といった全レーン共通ルール
- 階層ハーネス: 繰り返した失敗は、それが真である最も狭い階層（global/技術層/クライアント/プロジェクト）の一行として追加していく

## リファレンス

- [リポジトリ（nnguyenquangg/harness-engineering-kit）](https://github.com/nnguyenquangg/harness-engineering-kit)
- [OpenSpec](https://github.com/Fission-AI/OpenSpec)

## 元情報

- https://github.com/nnguyenquangg/harness-engineering-kit
