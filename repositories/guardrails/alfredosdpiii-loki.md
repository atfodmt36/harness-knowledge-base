---
title: "alfredosdpiii/loki — LLMを使わない決定論的な書き込み時AI Slop防止ガードレール"
url: "https://github.com/alfredosdpiii/loki"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["AI Slop", "ガードレール", "Hooks", "認知負荷", "Lint", "型チェック", "Claude Code", "Codex"]
source: "user"
source_name: "GitHub / alfredosdpiii"
added_date: "2026-12-17"
space_id: 191
---

# alfredosdpiii/loki — LLMを使わない決定論的な書き込み時AI Slop防止ガードレール

## 概要

AIコーディングエージェントとディスクの間に座り、編集が書き込まれる前に決定論的に品質とセキュリティを強制するRust製ガードレール（Stars約11、2026-12-17時点）。LLMを一切呼ばず、実言語アナライザと複雑度・結合・型・衛生・セキュリティ検査を単一バイナリで実行し、悪い書き込みは正確な修正ヒント付きで拒否する。SlopCodeBenchでの実測では、本番コードの erosion を全チェックポイントで0.0000に抑え、全関数を循環的複雑度10以下に保ったと報告する。指標のゲーミングを防ぐ対の検査や、検証者境界を不変にする設計など、AI Slop対策として具体的な工夫が詰まっている。

## 要点

- 書き込み前拒否を原則とする: 悪い抽象がディスクに載る前に止めることで、その上に3ファイル積み増す事故を防ぐ。検査はHEADとの新規差分だけが対象で、既存の負債では止めない
- ゲーミング対策の対検査: 複雑度上限（CC 10）には単一呼び出しヘルパーを呼び出し側へ畳む cc-gauge を対にし、分割による上限回避を失敗させる。ファイル分割と過分割の検出も対にする
- 義務台帳モデル: リファクタ途上の一時的な未使用import等はSQLの遅延制約のようにターン末やPR前に精算し、Tier-0のセキュリティ規則だけは即時ブロックする
- 検証者境界は不変: ポリシーは作業ツリーではなくコミット済みHEADから読み、ポリシーハッシュと抑制件数をロックして、シェル経由のフック回避も塞ぐ
- 自己修復: import順序のような副作用のない整形違反は自動修正し、エージェントのターンを無駄に消費しない

## リファレンス

- [リポジトリ（alfredosdpiii/loki）](https://github.com/alfredosdpiii/loki)
- [SlopCodeBench](https://github.com/SprocketLab/slop-code-bench)

## 元情報

- https://github.com/alfredosdpiii/loki
