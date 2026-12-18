---
title: "【別枠・概念】認知負荷理論とTeam Topologiesで考えるAI時代のソフトウェア開発（Qiita）"
url: "https://qiita.com/Yasushi-Mo/items/f04f47e9a35cd14ad288"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "認知負荷", "Cognitive Load Theory", "Team Topologies", "AI Slop", "レビュー負荷", "オンボーディング"]
source: "user"
source_name: "Qiita / Yasushi-Mo"
added_date: "2026-11-25"
space_id: 37
---

# 【別枠・概念】認知負荷理論とTeam Topologiesで考えるAI時代のソフトウェア開発（Qiita）

## 概要

「速く書けるのに、全体としてはしんどい」という AI 時代の違和感を、認知負荷理論（Sweller）と Team Topologies で整理した記事。認知負荷は3種に分かれ、AI は外在性負荷（読みにくいコード、一貫性のない書き方、把握すべき総量）を増やし、学習関連負荷（自分の中にスキーマを育てる作業）を削り、内在性負荷（課題自体の難しさ）はそのままにする可能性がある、という構造で説明する。チーム側では、生成量の急増でチームの認知容量（Team Topologies）を超え、レビュー滞留、全体像を持つ人の不在、オンボーディング困難、負債蓄積が起きる。

## 要点

- 外在性負荷を削る: ESLint・型・Formatter で一貫性を自動化し、AI へのルールを CLAUDE.md 等に構造化して「毎回違う書き方」を防ぐ。読むときの違和感処理に使うワーキングメモリを解放する
- 学習関連負荷を守る: 新しい領域では最初の実装を自分で書く、AI の出力を自分の言葉で説明できる状態を目指す、ペアプロ・モブプロで AI を使う。ここを削ると長期的に人が育たない
- 内在性負荷は一度に向き合う量で制御する: 1PRで扱う概念の数を減らす、タスクを意味のある単位に分ける、「なぜこの設計か」を説明させながら書かせる
- データの裏付けとして Faros AI（PRサイズ+154% 等）と GitClear（重複増・リファクタ減）の観測が引かれ、AI Slop の議論と地続きになっている

## リファレンス

- [原典（Qiita記事）](https://qiita.com/Yasushi-Mo/items/f04f47e9a35cd14ad288)
- [関連: GitClear調査（AI Slopの実証データ）](https://www.gitclear.com/coding_on_copilot_data_shows_ais_downward_pressure_on_code_quality)

## 元情報

- https://qiita.com/Yasushi-Mo/items/f04f47e9a35cd14ad288
