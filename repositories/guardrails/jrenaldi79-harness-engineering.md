---
title: "jrenaldi79/harness-engineering — 機械的強制に寄せた Claude Code プラグインと20超の実践マップ"
url: "https://github.com/jrenaldi79/harness-engineering"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["harness-engineering", "Claude Code", "プラグイン", "git hooks", "ガードレール", "TDD", "Lint", "Stars約129"]
source: "user"
source_name: "GitHub / jrenaldi79"
added_date: "2026-12-14"
space_id: 170
---

# jrenaldi79/harness-engineering — 機械的強制に寄せた Claude Code プラグインと20超の実践マップ

## 概要

コーディングエージェント向けのコンテキストエンジニアリングを、参照ガイドと Claude Code プラグインの形で提供するリポジトリ（Stars約129、2026-12-14時点、MIT、コミット117件）。出発点は「エージェントは書面の指示を聞かない」という問題意識で、解法をプロンプト改善ではなく機械的強制に置く。つまり git フックで悪いコードを着地前に止め、リンタで指示では拾えないものを拾い、ルールファイルは関係するときだけ読み込ませて注意力を浪費させない。OpenAI、Anthropic、Augment Code や Karpathy、Boris Cherny らの20超のベストプラクティスを具体的な実装パターンへ対応づけたガイドも同梱する。

## 要点

- /readiness: 既存コードベースを8つの柱と5段階の成熟度で採点し、不足と直す順序を示すレポートを出す。レポートは保存され変化の追跡ができる
- /setup: 対話的な質問でスタックを決め、CLAUDE.md の足場、強制スクリプト（シークレット走査、ファイルサイズ上限、テストの同置、自動生成ドキュメント、ドリフト検出）、コミット／push 時に走る git フック、リンタ／フォーマッタ設定、安全な権限既定値の .claude/settings.json まで一括設定する
- Git Hook Enforcement が中核: pre-commit は2秒未満で走り、pre-push とスマートなテストキャッシュで品質ゲートを機械化する。ファイルサイズ上限や複雑度の赤旗といった Quality Gates も含む
- ルールは path-scoped rules として配置し、漸進的開示で必要なときだけ読ませる。CLAUDE.md の自動生成セクションでドキュメントとコードの同期も保つ
- 計画系の位置づけも整理している: 大規模なら BMAD、機能開発なら Superpowers、複数LLMの敵対的レビュー、総合設定なら Everything Claude Code、という使い分けガイドがある

## リファレンス

- [リポジトリ（jrenaldi79/harness-engineering）](https://github.com/jrenaldi79/harness-engineering)

## 元情報

- https://github.com/jrenaldi79/harness-engineering
