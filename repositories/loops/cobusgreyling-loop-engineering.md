---
title: "cobusgreyling/loop-engineering — ループエンジニアリングの実践パターン集とCLI（loop-audit／init／cost）"
url: "https://github.com/cobusgreyling/loop-engineering"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["ループエンジニアリング", "Loop Engineering", "自律実行", "GitHub Actions", "Claude Code", "Codex", "コスト管理", "Stars約1.2万"]
source: "user"
source_name: "GitHub / Cobus Greyling"
added_date: "2026-11-29"
space_id: 74
---

# cobusgreyling/loop-engineering — ループエンジニアリングの実践パターン集とCLI（loop-audit／init／cost）

## 概要

『プロンプトを書くのをやめ、ループを設計せよ』を掲げるループエンジニアリングの実践リポジトリ（Stars約1.2万、2026-11-29時点、MIT）。自分で次のプロンプトを打つ代わりに、仕事の発見→エージェントへの受け渡し→結果の検証→状態の永続化を行う仕組みを設計するためのパターン集、スターター、CLIツールを収める。Addy OsmaniとBoris Chernyのループエンジニアリング論に着想を得ており、学術論文のコミュニティ参照実装としても取り上げられた。CLIは npx @cobusgreyling/loop で init／doctor／status／audit／cost を提供し、Claude Code、Codex、Grok、OpenCode等に対応する。

## 要点

- パターンは運用の型で揃っている: Daily Triage（課題・CI・依存の健全性維持）、PR Babysitter、CI Sweeper、Dependency Sweeper、Changelog Drafter、Post-Merge Cleanup、Issue Triage、Thin loop（GitHub Actionsだけで回す最小構成）など。各パターンに実行間隔とコスト感が付く
- 導入は段階制: L1 report（報告のみ）→ L2 assisted → L3 unattended。検証役が1週間正しかったことを確認してから次へ進めるのが原則で、初週は報告のみが推奨される
- Loop Readyスコアはファイルの有無ではなく直近の実行実績を重く見る。30日放置されたSTATE.mdはL3とはみなさない、という運用の現実に即した設計
- コスト管理が部品化されている: loop cost でパターンと自律レベルのコストを見積もり、loop-budgetやloop-constraints、実行ログで暴走を抑える。『無人ループは無人のミスをする』と明記し、失敗事例も成功事例と並べて収録する
- 状態はSTATE.md／LOOP.mdに永続化し、仕事の発見から検証までをループ側に寄せることで、人はループの外側から設計と判断に集中する

## リファレンス

- [リポジトリ](https://github.com/cobusgreyling/loop-engineering)
- [Addy Osmani: Loop Engineering](https://addyosmani.com/blog/loop-engineering/)

## 元情報

- https://github.com/cobusgreyling/loop-engineering
