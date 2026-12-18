---
title: "plugins/pstack/README.md at f721e2e75332b198f66655db96d7c6446fc36a0e"
url: "https://git.tla.so/erickim/plugins/src/commit/f721e2e75332b198f66655db96d7c6446fc36a0e/pstack/README.md"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "AI駆動開発", "Cursor", "サブエージェント", "検証・ガードレール", "ループ・自律実行"]
source: "auto"
source_name: "git.tla.so"
added_date: "2026-12-18"
space_id: 197
---

# plugins/pstack/README.md at f721e2e75332b198f66655db96d7c6446fc36a0e

## 概要

Meta・Netflix・Cursor での経験と React コアチームでの活動を持つ著者 poteto が、Cursor で日常的に使うスキル群をまとめた pstack の README。Cursor を単なる補完ではなく実在のエンジニアリングチームのように振る舞わせることを狙い、量ではなく少なく高品質で検証可能なコードを書くことを原則とする。入口となる /poteto-mode が要求に応じてプレイブックと他スキルを選択し、モデル分担やハーネスの制約検出も含めて厳密な作業を進める。

## 要点

- 導入は /add-plugin pstack 後、/setup-pstack で推論予算と利用モデルを選び、厳密さが必要な作業では /poteto-mode を起点にする。迷った場合の /poteto-help と、初回タスクを通すガイドも用意される
- /setup-pstack はハーネス側の境界を検出する前提で設計され、カタログにあるモデルが全てと仮定しない。ネイティブなサブエージェントが使える環境ではそれを使い、使えない場合は読み取り専用の異系統モデルによるクロスファミリーレビューのための外部ランナーを確認して使う
- 既定のモデル分担は、機能追加・リファクタリング・バグ修正・性能・hillclimb 等のコード委任を Grok に、最も難しい変更・文章・判断を Opus 5.5 に割り当て、既定パネルを Opus 5.5 / Grok とする
- /poteto-mode は要求を読んでプレイブックを選び、必要な他スキルを段階ごとに呼び出す入口スキル。23種のプレイブックには、読み取り専用の investigation、再現→根本原因→ランタイム証拠で直す bug fix、ベースラインと比較する perf、1指標を科学的に改善し続ける hillclimb 等が含まれる
- 狙いは行数の最大化ではなく逆で、少なく高品質で検証可能なコードを書くこと。それにより深く任せられるエージェントを複数並列に走らせる fearless parallelism や、就寝中のスタックのマージまでを含む夜間実行を信頼できるようにする

## リファレンス

- [pstack README (erickim/plugins, Forgejo)](https://git.tla.so/erickim/plugins/src/commit/f721e2e75332b198f66655db96d7c6446fc36a0e/pstack/README.md)

## 元情報

- https://git.tla.so/erickim/plugins/src/commit/f721e2e75332b198f66655db96d7c6446fc36a0e/pstack/README.md
