---
title: "chen9965/shift — 競合パッチを並列生成し独立テストで判定するArena型ハーネス"
url: "https://github.com/chen9965/shift"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["ハーネス", "並列実行", "git worktree", "テスト駆動開発", "SWE-bench", "MCP", "Claude Code", "Stars約1,400"]
source: "auto"
source_name: "GitHub / chen9965"
added_date: "2026-12-23"
space_id: 229
---

# chen9965/shift — 競合パッチを並列生成し独立テストで判定するArena型ハーネス

## 概要

1つのバグに対して複数の競合パッチを並列に生成し、パッチを見ていない第三のワーカーが要件だけから独立にテストを設計して、ジャッジがdiffとテスト証拠を比較して採否を決めるオープンソースのコーディングエージェント用ハーネス（Stars約1,400、2026-12-23時点、MIT、TypeScript、2026-11-30公開）。各候補は分離されたgit worktreeで編集され、通常テストでは区別できない候補同士の差を、契約から書いたテストで切り分ける点が核にある。CLI・MCPサーバー・Web・デスクトップの4形態で提供され、Claude CodeやCodexからスキル／MCP経由で呼び出せる。SWE-bench Pro V2 HARD-51サブセットでDeepSeek V4.1 Flashが48/51タスクを解決した記録（平均コスト1試行あたり約0.38〜0.64ドル）を台帳つきで公開している。

## 要点

- Fast Arenaは偵察の後に1モデルへ3つの並列ジョブを与える：2人のワーカーが独立に修正し、3人目がどちらのパッチも見ずに要件からチェックを設計し、ジャッジがdiffとテスト証拠を比較する
- フルArenaでは第3の実装と差分テスト作者が加わり、候補同士が食い違う入力を探して「既存テストは全部通るが意味が違う」パッチを炙り出す
- 各候補は別々のgit worktreeで編集され、アイソレーションチェックを通った場合のみ並列書き込みが許される。適用前にdiffとテスト記録を人間がレビューする前提
- 提供形態はSkill（npx skills add）・MCPサーバー（shift_arena_solve等の4ツール）・CLI・Web・デスクトップで、中断したArena実行の再開（resume）にも対応する
- 専門家スキルを「AI従業員」として雇うSkill Marketを内蔵し、gstackのプロダクトレビューやMatt PocockのTDD等の実証済み方法論をコミット／ハッシュ固定で取り込める
- ベンチマークは台帳（task ledger）でケースごとに記録・公開され、結果だけでなくコストと証拠を検証可能にしている

## リファレンス

- [リポジトリ（chen9965/shift）](https://github.com/chen9965/shift)

## 元情報

- https://github.com/chen9965/shift
