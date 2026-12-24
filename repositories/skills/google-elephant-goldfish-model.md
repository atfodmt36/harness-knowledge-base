---
title: "google/elephant-goldfish-model — コードを書く前に仕様を起草し、文脈ゼロのレビュアーに壊させるGoogleのEGMプラグイン"
url: "https://github.com/google/elephant-goldfish-model"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["EGM", "Elephant-Goldfish", "仕様駆動開発", "Google公式", "Agent Skills", "コードレビュー", "Claude Code", "Codex", "Stars約2.8万"]
source: "user"
source_name: "GitHub / Google"
added_date: "2026-12-24"
space_id: 238
---

# google/elephant-goldfish-model — コードを書く前に仕様を起草し、文脈ゼロのレビュアーに壊させるGoogleのEGMプラグイン

## 概要

Googleが2026-10-22にオープンソース公開した、仕様駆動開発（SDD）のためのプラグイン Elephant-Goldfish Model（EGM）（Stars約2.8万＝28,134、Forks約2,100、2026-12-24時点、Apache-2.0）。モデルではなく、スキル・レビュアーペルソナ・文書標準のセットで、Google社内では数千人のエンジニアが本番コードの開発に毎日使っているとされる。核は役割の非対称性で、プロジェクト文脈を全部持つ長いセッション「Elephant」がコードを書かずに設計仕様を起草し、会話履歴を持たない新規サブエージェント「Goldfish」が仕様と参照コードだけを読んで前提の抜けを敵対的に突く。人間がトレードオフを解いて設計を承認してから実装に入るため、誤った前提をPRではなくMarkdownの段階で潰せる。Antigravity、Claude Code、Codex、ChatGPT等に対応し、新規サブエージェントを作れない環境ではレビューを止める設計。公式サポート対象外の研究・社内ツール由来の公開である点も明記されている。

## 要点

- 役割分担が核: Elephant（文脈・要件・過去の決定を持ち仕様を起草、コードは書かない）／Goldfish（文書と参照資料のみ、会話履歴なしで抜け・曖昧さ・実装リスクを探す）／人間（トレードオフ解決と設計承認）
- 中核フローは3段階: /egm-brainstorm でアイデアを詰めて concepts_brief.md、/egm-draft で設計書を節ごとに起草、/egm-review で新規文脈のレビュアーが5段階（Zoom Out、理解、設計批判、中間Zoom Out、実装可否）で検証する
- 派生スキルも同梱: /egm（ワークフロー選択・再開）、egm-resolve（指摘対応）、egm-review-loop（レビュアー群の実行）、egm-drift-report（仕様と現行コードの乖離検出）、egm-bootstrap（既存コードベースの文書化）、egm-lite（小さな変更の高速版）で計9スキル
- 導入はプラグイン丸ごとが前提（スキルが agents/ や文書標準リソースを読むため、skillsフォルダだけのコピーでは壊れる）。Claude Codeは marketplace add + plugin install、Codex・Antigravity・ChatGPTにも各ホストの導入経路がある
- Goldfishレビューは本物の新規サブエージェント文脈が必須で、作れないホストではレビュー自体を停止する。レビューはテストや人間のコードレビューの代替ではないとREADMEも明記し、ホストの指示ファイルがレビュアーへ漏れる等の既知の限界はハーネスガイドに開示されている
- 任意でOpenSpec Changeバンドル形式（lite/full）でも同じスキルを使える。方法論の出発点は Dave Rensin のエッセイ「Elephants, Goldfish, and the New Golden Age of Software Engineering」

## リファレンス

- [リポジトリ（google/elephant-goldfish-model）](https://github.com/google/elephant-goldfish-model)
- [Google Open Source Blog: Introducing the Elephant-Goldfish Model plugin（2026-10-22）](https://opensource.googleblog.com/2026/10/introducing-elephant-goldfish-model-plugin.html)
- [プロジェクトサイト（egm.dev）](https://egm.dev)
- [Dave Rensin: Elephants, Goldfish, and the New Golden Age of Software Engineering](https://medium.com/@drensin/elephants-goldfish-and-the-new-golden-age-of-software-engineering-c33641a48874)

## 元情報

- https://github.com/google/elephant-goldfish-model
