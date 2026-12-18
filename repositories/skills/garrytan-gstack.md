---
title: "garrytan/gstack — CEOからQAまで、役割型スラッシュコマンドで作る仮想開発チーム"
url: "https://github.com/garrytan/gstack"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["gstack", "Garry Tan", "役割型", "office-hours", "レビュー", "QA", "GBrain", "Stars約14.3万"]
source: "user"
source_name: "GitHub / Garry Tan（Y Combinator CEO）"
added_date: "2026-11-25"
space_id: 8
---

# garrytan/gstack — CEOからQAまで、役割型スラッシュコマンドで作る仮想開発チーム

## 概要

Y Combinator CEO Garry Tan が毎日使う Claude Code セットアップの公開版（Stars約14.3万、2026-11-25時点、MIT）。CEO（製品の再考）、エンジニアリングマネージャ（アーキテクチャ固定）、デザイナー、レビュアー、QAリード（実ブラウザで確認）、セキュリティ責任者（OWASP+STRIDE）、リリースエンジニアといった役割をスラッシュコマンド／スキルで演じ分ける。/office-hours で要求を問い直して設計ドキュメントを作るところからスプリントが始まる。永続知識 GBrain と組み合わせる運用も含む。

## 要点

- レビューの多角性が売り: /plan-ceo-review、/plan-eng-review、/plan-design-review など計画段階で役割ごとにレビューを分ける
- /review はテストが拾いにくいバグ（競合、N+1、信頼境界の破れ）を差分から探し、/qa は実ブラウザで再現して直す
- 正直な自己評価が特徴的: READMEに「バグ修正率を上げるものではない。100件の日常バグで gstack あり58件・なし61件」と自社ベンチ結果と訂正へのリンクを載せている。価値はワークフロー・レビュー・出荷手順・安全ガードにあると明言
- チームモードでは共有リポジトリに自動更新チェックが入り、バージョンずれを防ぐ。Codex/OpenCode/Cursor等への導入も setup の --host で対応

## リファレンス

- [リポジトリ](https://github.com/garrytan/gstack)

## 元情報

- https://github.com/garrytan/gstack
