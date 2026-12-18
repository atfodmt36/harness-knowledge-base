---
title: "pstack · Build Daily"
url: "https://builddaily.io/resources/pstack/"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "service"
tags: ["ハーネス", "ハーネスエンジニアリング", "ガードレール", "コードレビュー", "テスト駆動開発", "ループエンジニアリング"]
source: "auto"
source_name: "builddaily.io"
added_date: "2026-12-01"
space_id: 85
---

# pstack · Build Daily

## 概要

pstackはpoteto（Lauren Tan）によるMITライセンスのCursor向けスキルパックで、Cursorでの日常的な出荷に使われるスキルをまとめたものと説明される。中核は「prove it works」で、エージェントの完了報告を鵜呑みにせず、代理指標ではなく実際の成果物を証拠として検証することにある。入口の /poteto-mode が課題に応じたプレイブックを選択し、理解・設計・TDD・並列試行・敵対的レビュー等のスキルを必要に応じて組み合わせる。Build DailyではこれをClaude Codeへ移植して検証ループに使った経験も記録されている。

## 要点

- 中核の失敗パターンは『エージェントが完了と言ったが実際は完了していない』ことであり、原則は証拠による検証。ビルド成功などの代理指標ではなく、実際の成果物を確認する
- 単一の入口スキル /poteto-mode が要求を読み、バグ修正・機能追加・リファクタリング・性能・調査・出荷・自律実行・多段階計画などのプレイブックに振り分け、その手順をTodoに展開して必要なスキルを呼び出す
- 状況別スキルとして、コード理解の how／why、実装前にモジュール形状を決める architect のほか、tdd、blast-radius、reflect などが用意される
- 並列・敵対的レビューの仕組みとして、同一課題への複数試行から良い部分を統合する /arena、問題を分割して並列作業し報告を集約する /swarm、interrogate 等がステップに応じて使われる
- 導入はCursorで /add-plugin pstack を実行し、/setup-pstack で役割ごとのモデルと推論予算を選ぶ。目標は行数を増やすことではなく、より少ないコードでより高い品質を目指すこととされる
- Claude Codeへの移植では、上流が呼び出しごとにモデルを渡すのに対しClaude Codeはサブエージェント定義にモデルと推論努力を紐付けるため、code・deep reasoning・panel・review・worker等の役割ごとにエージェント化し、/setup-pstack がその定義を書き換える形になった

## リファレンス

- [pstack · Build Daily](https://builddaily.io/resources/pstack/)

## 元情報

- https://builddaily.io/resources/pstack/
