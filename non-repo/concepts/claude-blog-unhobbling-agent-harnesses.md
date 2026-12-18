---
title: "【別枠・概念】Unhobbling agent harnesses（Anthropic）— 古いモデルの弱点を補った構造を外す"
url: "https://claude.dev/blog/unhobbling-agent-harnesses"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "ハーネスエンジニアリング", "Anthropic公式", "harness-audit", "アンチパターン", "ガードレール"]
source: "user"
source_name: "Anthropic / claude.dev Blog（Lance Martin、2026-12-08）"
added_date: "2026-12-11"
space_id: 147
---

# 【別枠・概念】Unhobbling agent harnesses（Anthropic）— 古いモデルの弱点を補った構造を外す

## 概要

Anthropic公式の Playbooks 記事（Lance Martin、2026-12-08公開）。ハーネスエンジニアリングは構造を足す営みだが、モデルが強くなると、かつての弱点を補うために足した構造が逆に足かせ（hobble）になる。最適な構造の量（goldilocks zone）はモデル世代ごとに「より少なく、より高い性能」の方向へ移る、というのが全体の主張。サポートデスクのトイベンチマーク（Opus 5.5、44チケット）でアンチパターンを1つずつ植えて測った実測つきで、数値は例示と明記されている。監査コマンド harness-audit / prompt-audit（claude-api スキル）も同時に公開された。

## 要点

- アンチパターンは3族: (1)モデルがもう持っていない弱点への当て布（検証の儀式、冗長なレビュー段階、推論の足場）、(2)解き方の押し付け（固定手順、狭い単機能ツール、委譲の強制と固定のサブエージェント役職）、(3)資源シグナルの隠蔽・歪曲（小さすぎるトークン予算、時間感覚の欠如、IMPORTANT/MUST等のブースター）
- 実測（トイベンチ、個別ベースラインで加算不可）: 検証の儀式 +23%コスト、ツール呼び出しごとのレビュアー +89%、専門サブエージェントへの委譲強制 +55%、『extra careful』ブースター +11%、いずれも精度向上なし。6,000トークン予算では後半チケットの解決率が100%→41%に低下
- Claude Code は Opus 5 / Fable 5 世代でシステムプロンプトの80%超を削除し、コーディング評価に測定可能な低下なし。固定ルール（コメントを避けよ）は文脈への委任（周囲のコードの密度・命名・慣用に合わせよ）へ置き換えた
- 残すべきガードレール: 境界を強制するツール、必須の人間承認、資源のハードな上限、適用条件と理由を説明するドメインルール。検証は「完了時に明確な完了条件に対して1回」が原則で、中間レビューは削る
- 監査の入口: Claude Code では /doctor prompt-audit、自作ハーネスでは /claude-api prompt-audit と /claude-api harness-audit（claude-api スキル内）

## リファレンス

- [原典（Anthropic / claude.dev Blog）](https://claude.dev/blog/unhobbling-agent-harnesses)
- [監査コマンドの実体: anthropics/skills（claude-api スキル）](https://github.com/anthropics/skills)
- [読解記事: Unhobbling agent harnessesを読む（Zenn / aoken、2026-12）](https://zenn.dev/aoken/articles/2f5c9e3b837233)

## 元情報

- https://claude.dev/blog/unhobbling-agent-harnesses
