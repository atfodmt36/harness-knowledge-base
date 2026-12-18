---
title: "thedotmack/claude-mem — セッションを越える永続メモリ（hooksで記録し圧縮して注入）"
url: "https://github.com/thedotmack/claude-mem"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["claude-mem", "永続メモリ", "コンテキスト", "hooks", "Claude Code", "Codex", "マルチハーネス", "Stars約12万"]
source: "user"
source_name: "GitHub / thedotmack（Alex Newman）"
added_date: "2026-11-27"
space_id: 61
---

# thedotmack/claude-mem — セッションを越える永続メモリ（hooksで記録し圧縮して注入）

## 概要

コーディングエージェントのセッション横断メモリを実装するプラグイン（Stars約12万、2026-11-27時点、Apache-2.0）。セッション中のツール利用をライフサイクルhooksで捕捉し、別エージェント（observer）が観測記録として意味圧縮してSQLite等に保存、次回セッション開始時に短い索引として注入し、詳細は必要時のみ段階的に開く（progressive disclosure）。Claude Codeが本命だがCodex、Cursor、OpenCode、Gemini等15前後のエージェントに対応する。ハーネス観点では「文脈と記録を製品機能ではなく外付けの仕組みで持つ」代表例で、NTTデータの自律改善ハーネスが自作した記録・文脈層を既製品で担う位置づけ。

## 要点

- 仕組みはhooksが本体: SessionStart/UserPromptSubmit/PreToolUse/PostToolUse/Stop/SessionEnd等のライフサイクルで観測を集め、ワーカーが要約して保存する
- 注入は段階開示: 次セッションはまず50-100トークン程度の索引行から始め、詳細はMCP検索ツールで3段階（索引→時系列→詳細）に引くため、メモリが文脈を膨らませない
- 保存先はローカル ~/.claude-mem（SQLite＋Chroma）。<private>タグで囲んだ内容は保存しない設計で、クラウド同期はオプトイン
- 導入は npx claude-mem install か Claude Codeのプラグインマーケットプレイス経由。npmのグローバル導入だけではhooksが登録されない点に注意
- 注意点: 独自ベンチではSWE-bench Verified 133課題で記憶あり42.6%・なし35.3%と主張するが共有ベンチマークではない。トークン消費が増える事例（Issue報告）もあるため、注入量の設定を最初に確認すべき

## リファレンス

- [リポジトリ（thedotmack/claude-mem）](https://github.com/thedotmack/claude-mem)
- [公式ドキュメント](https://docs.claude-mem.ai)
- [解説・検証レビュー（Vectorize、2026-11-23時点のStars等）](https://vectorize.io/articles/claude-mem)

## 元情報

- https://github.com/thedotmack/claude-mem
