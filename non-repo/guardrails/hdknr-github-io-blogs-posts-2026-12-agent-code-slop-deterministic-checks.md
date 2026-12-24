---
title: "【概念】AIが書くコードを「スロップ」にしない — 決定論的な制約と検証をコードベースに組み込む（hdknr blog）"
url: "https://hdknr.github.io/blogs/posts/2026/12/agent-code-slop-deterministic-checks/"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "AI Slop", "Lint", "型チェック", "決定論的チェック", "形式検証", "コードレビュー"]
source: "auto"
source_name: "hdknr.github.io"
added_date: "2026-12-24"
space_id: 237
---

# 【概念】AIが書くコードを「スロップ」にしない — 決定論的な制約と検証をコードベースに組み込む（hdknr blog）

## 概要

Lauren Tan（poteto）氏の講演「All Code Is Slop (Except Mine)」（AI Engineer、2026年11月）の要点を整理し、ESLintとdependency-cruiserで実際に試した日本語記事（2026-12-09公開）。Tan氏は講演前月に約3,000件のPRを本番に出しながら差し戻し率約0.5%を保った実践から、品質の鍵はルールファイルへの書き足しではなく、lint・型・実行時／形式検証といった決定論的なチェックをコードベース自体に組み込むことだと説く。投資先は「信頼の逆ピラミッド」（コードそのもの→lint・型・テスト→検証→文章の順に厚く）で整理され、コードベースはエージェントの「記憶」になるため悪いパターンは真似されて広がる、コメントは強制できないので99%禁止して修正はlintルール化する、レビューはコードではなく検証の証拠を見る、といった原則が並ぶ。後半では useEffect の使用場所制限、コメント禁止、プロセス間import禁止の3ルールを実装し、エラーメッセージに直し方を書く設計を実演している。

## 要点

- 信頼の逆ピラミッド：投資は 1.コードそのもの（API設計・アーキテクチャ）→ 2.lint・型・コンパイラ・テスト → 3.実行時／形式検証 → 4.文章（ルール・Skill・AGENTS.md）の順に厚くし、文章層は薄く保つ
- 原則は「エージェントを正すたびに、それを決定論的なチェックに変える。またはより良いAPI設計で問題を根こそぎなくせないか考える」。ルールファイルに1行足す前にチェック化を検討する
- コードコメントは古くなる・読まれない・言い訳を与える・強制できない、として99%禁止。代わりにlintのエラーメッセージへ「代わりに何を使うか」まで書いてエージェントへの指示にする
- レビュー対象はコードから検証の証拠（動画・スクリーンショット・形式検証の結果）へ移る。TLA+のモデル検査、Leanの証明、性質ベーステスト（Bombadil）も環境の一層として位置付ける
- 筆者の再現では、例外はディレクトリで決める（useEffectを使える場所を framework 配下1か所に絞る）ことで判断の余地をなくし、終了コードでCIやエージェントの検証コマンドにそのまま組み込める形にしている

## リファレンス

- [AI が書くコードを「スロップ」にしない — 決定論的な制約と検証をコードベースに組み込む（hdknr blog）](https://hdknr.github.io/blogs/posts/2026/12/agent-code-slop-deterministic-checks/)
- [pstack（cursor/plugins）](https://github.com/cursor/plugins)

## 元情報

- https://hdknr.github.io/blogs/posts/2026/12/agent-code-slop-deterministic-checks/
