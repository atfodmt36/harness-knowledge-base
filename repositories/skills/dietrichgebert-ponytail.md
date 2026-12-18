---
title: "DietrichGebert/ponytail — 「書かないコードが最良」と説く YAGNI ラダーのスキル"
url: "https://github.com/DietrichGebert/ponytail"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Ponytail", "YAGNI", "AI Slop防止", "最小実装", "コードレビュー", "監査", "マルチハーネス", "Stars約20.5万"]
source: "user"
source_name: "GitHub / Dietrich Gebert"
added_date: "2026-12-05"
space_id: 112
---

# DietrichGebert/ponytail — 「書かないコードが最良」と説く YAGNI ラダーのスキル

## 概要

「部屋で一番怠惰なシニア開発者のように考えさせる」スキル（Stars約20.5万、2026-12-05時点、MIT）。コードを書く前にラダー（段梯）を上から当てる: その機能は要るか→コードベースに既にあるか→標準ライブラリでできるか→プラットフォーム標準機能か→導入済み依存か→1行で書けるか→最後に最小実装、という順で「書かない／再利用する」を既定にする。単一の SKILL.md が本体で、20種前後のエージェント向けにプラグイン／ルールとして配布される。作者のベンチマークではコード量・時間・コストの大幅減と、リスクの高いロジックへのテスト付帯率の向上を主張している（数値は作者測定）。

## 要点

- ラダーは問題理解の後に適用する。「解法については怠惰に、読むことについては怠惰にならない」が原則で、信頼境界の検証・データ損失対策・セキュリティ・アクセシビリティは削減対象から明示的に外す
- 分岐・ループ・パーサ・金額・セキュリティに関わるロジックには小さなテストを1つ残す決まり。返答の最後に「省略したこと・確認していないこと・残るリスク」を必ず書かせる
- /ponytail-review は差分だけでなく変更が触れるコード全体を読み、バグ・セキュリティ・実負荷・テスト不足・削減余地を「何が起き、どう直し、放置するとどうなるか」付きで指摘。/ponytail-audit はリポジトリ全体版、/ponytail-debt は先送りした shortcut: コメントを台帳化する
- 作者ベンチマーク（Claude Code、39タスク、同一条件比較）: Ponytail 5 でコード量-53%・時間-41%・コスト-26%を主張。ただし測定は作者自身のもので、第三者検証ではない点に注意
- Claude Code 向けにコスト・トークン・再利用率・テスト結果を表示するステータスバンドと、セッション横断のローカル集計 board も同梱する

## リファレンス

- [リポジトリ](https://github.com/DietrichGebert/ponytail)

## 元情報

- https://github.com/DietrichGebert/ponytail
