---
title: "MaryCache/tsuzuri — 執筆意図と文機能つきで一文ずつ書かせる日本語執筆スキル＋閲覧アプリ"
url: "https://github.com/MaryCache/tsuzuri"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["日本語", "可読性", "Agent Skills", "執筆意図", "レビュー負荷", "認知負荷", "yomiyasu", "Claude Code", "Codex", "Stars約140"]
source: "user"
source_name: "GitHub / MaryCache"
added_date: "2026-11-25"
space_id: 47
---

# MaryCache/tsuzuri — 執筆意図と文機能つきで一文ずつ書かせる日本語執筆スキル＋閲覧アプリ

## 概要

AIコーディングエージェントに日本語の文章を書かせる際の品質とレビューしやすさを上げるスキル＋閲覧アプリ（Stars約140、2026-11-25時点、MIT。2026-11-23公開の新しいリポジトリ）。核のアイデアは、各文を書く前に「その文で読み手に何をするか」を執筆意図として AI に先に書かせ、書いた後に文機能（役割・前の文との接続・重要度）を付けさせること。流れは要件定義書→設計書→一文ずつ執筆→意図を果たしたかで自己レビュー→校正辞書で表記統一と yomiyasu で推敲→文脈を与えない別の AI に読ませてつまずきを直す、という段階式。人間は閲覧アプリで文ごとの意図と機能を見ながら、違和感のある文にコメントして修正を依頼する。

## 要点

- 位置づけが他の推敲スキルと違う: yomiyasu や natural-japanese が「書かれた文を直す」のに対し、tsuzuri は「書く過程と思考を可視化してレビュー可能にする」。AI Slop 対策として、意図の痕跡を残すことで人間の意図再構築コスト（認知負荷）を下げる方向
- 執筆意図には「読み手が何を得るか（だから何？）」を問う。答えられない意図は書き手都合の並び（Writer-Based prose）とみなして、読み手が得るものから書き直させる
- 文機能の語彙に学術的な裏付けがある: 接続は市川孝の文の連接8類型、重要度は修辞構造理論（RST）の核／衛星。ただし判定は人でも一致しにくいので「正解ではなく目安」として扱う留保つき
- 安全側の規則: 自己レビューで、材料に無い事実が必要な案や、意味・数値・確かさが変わる案は自動反映せず理由をユーザーに伝える。「要件で止めて」「設計で止めて」と段階ごとに人の確認を挟める

## リファレンス

- [リポジトリ](https://github.com/MaryCache/tsuzuri)
- [前提スキル: yomiyasu](https://github.com/nanaism/yomiyasu)

## 元情報

- https://github.com/MaryCache/tsuzuri
