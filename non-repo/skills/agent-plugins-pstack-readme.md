---
title: "Readme of lucanerlich/pstack"
url: "https://agent-plugins.directory/lucanerlich/pstack/readme"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "ハーネスエンジニアリング", "ループエンジニアリング", "自己改善ループ", "ガードレール", "Cursor"]
source: "auto"
source_name: "agent-plugins.directory"
added_date: "2026-12-16"
space_id: 181
---

# Readme of lucanerlich/pstack

## 概要

pstackは、Cursorを単なるコード生成器ではなく実務的なエンジニアリングチームとして動かすためのスキル集である。作者がCursor等での日常業務で使う厳密な進め方をまとめ、コード量ではなく、より少なく検証可能な高品質コードを目指す。中心となる /poteto-mode が課題に応じてプレイブックとモデルを使い分け、調査、バグ修正、性能改善から一晩かける自律実行や複数PRの統括までを担う。

## 要点

- 目的はコード量の最大化ではなく逆で、量を抑えて検証可能な高品質コードを書くこととし、信頼できる単一エージェントの深掘りを前提に複数エージェントの並列実行を可能にする
- 導入は /add-plugin pstack の後、/setup-pstack で推論予算と使用モデルを選び、厳密さが必要な作業では冒頭に /poteto-mode を付ける。困った場合は /poteto-help で適したスキルを尋ねられる
- /poteto-mode は要求を読み取り23種のプレイブックから選び、必要な他スキルを段階に応じて自動で呼び出す中核スキル。モデル分担の既定は opus 5.5 / grok で、実装系の委任は grok、難易度の高い変更・文章・判断は opus 5.5 に振り分ける
- プレイブックの例: investigation は読み取り専用の調査、bug fix は再現・根本原因特定・実行時証拠による修正と検証、perf はベースラインに対する計測と改善、hillclimb は仮説ごとに前後計測し承認された改善ごとに1コミットする反復改善
- 長時間・自律系のプレイブックも含む: autonomous run は長タスクを止まらず完了まで進め、orchestrate は複数日にわたる積み重ねPRとサブエージェント群を1つのコーディネータが担い、autopilot-full はPRごとに担当者を置き独立PRをマージまで進める

## リファレンス

- [Readme of lucanerlich/pstack · Agent Plugins Directory](https://agent-plugins.directory/lucanerlich/pstack/readme)
- [lucanerlich/pstack (GitHub)](https://github.com/lucanerlich/pstack)

## 元情報

- https://agent-plugins.directory/lucanerlich/pstack/readme
