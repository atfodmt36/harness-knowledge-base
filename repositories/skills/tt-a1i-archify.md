---
title: "tt-a1i/archify — コードベースを検証済み対話図にするスキルとCIドリフトガード"
url: "https://github.com/tt-a1i/archify"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Agent Skills", "アーキテクチャ図", "コードベース理解", "PRレビュー", "CI/CD", "GitHub Actions", "Stars約11.6万"]
source: "auto"
source_name: "GitHub / tt-a1i"
added_date: "2027-01-01"
space_id: 289
---

# tt-a1i/archify — コードベースを検証済み対話図にするスキルとCIドリフトガード

## 概要

アイデア・文書・コードベースを、検証済みの対話型HTML図解や1ページ説明（explainer）に変換するAgent Skill（Stars約11.6万、Forks約8,000、2027-01-01時点、Apache-2.0、JavaScript製、skills.shで20万超インストールとREADME表示）。図は10種の図型を持ち、生成物は単体HTMLとしてオフラインで直接編集できる。リポジトリ診断（Architecture Diagnosis）は依存循環・密結合モジュール・複雑度ホットスポット・レイヤー規則違反を出典つきで示し、修正タスクとしてエージェントへ戻せる。PRウォークスルーでは変更箇所を図に印付けでき、同梱の archify-action（GitHub Action）は fail-on-drift と sticky PRコメントで図と実コードの乖離をCIで検出する。コード理解とレビュー負荷の低減を、図解と検証の仕組みで担うスキルである。

## 要点

- 生成図は検証済み単体HTMLで、オフライン直接編集（Shift+E）やExcalidraw／PPTX書き出しに対応。MCPサーバー（決定的ツール8種）としても動く
- Architecture Diagnosis: 依存循環・密結合・複雑度・レイヤー違反を出典（コミット固定）つきで報告し、修正タスクとしてエージェントへ渡せる。対応言語はJS/TS、Python、Java、Kotlin、Go、Rust、C/C++
- PRウォークスルーと archify-action によるCIドリフトガード（fail-on-drift、stickyコメント）で、アーキテクチャ図の陳腐化を機械検出する
- Explainerは結論先行・出典番号つきの1ページ回答を生成し、主張の検証可能性を保つ形式になっている

## リファレンス

- [リポジトリ（tt-a1i/archify）](https://github.com/tt-a1i/archify)
- [公式サイト（archify.si）](https://archify.si)

## 元情報

- https://github.com/tt-a1i/archify
