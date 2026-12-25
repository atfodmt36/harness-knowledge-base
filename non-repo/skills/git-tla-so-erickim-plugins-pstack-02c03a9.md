---
title: "plugins/pstack at 02c03a9deddad3aef581da053cecf9603b8caba1 - erickim/plugins - Forgejo"
url: "https://git.tla.so/erickim/plugins/src/commit/02c03a9deddad3aef581da053cecf9603b8caba1/pstack"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "AI Slop", "ループエンジニアリング", "Cursor", "並列エージェント", "検証"]
source: "auto"
source_name: "git.tla.so"
added_date: "2026-12-25"
space_id: 239
---

# plugins/pstack at 02c03a9deddad3aef581da053cecf9603b8caba1 - erickim/plugins - Forgejo

## 概要

pstackは、Meta・Netflix・Cursorでの経験とReact Compilerへの関与を持つpoteto氏が日常的に使うスキル群をまとめたプラグインで、Cursorを単一エージェントから本格的なエンジニアリングチームのように振る舞わせることを狙う。中心となる `/poteto-mode` が依頼内容に応じて16種のプレイブックから手順を選び、Todo管理、他スキルへのルーティング、モデル別の分業を自動で行う。再現・計測・検証を前提にコード量ではなく品質を優先し、複数エージェントの並列実行や夜間の自律的なマージまでを可能にする設計である。

## 要点

- 導入は `/add-plugin pstack` 後、`/setup-pstack` で使うモデルを選び、厳密さが必要な作業では `/poteto-mode` を起動するだけでよい。他のスキルは状況依存で、モード側が必要に応じて呼び出す
- 16種のプレイブックを用意し、読み取り専用の調査、再現・根本原因特定・実行時証拠によるバグ修正、ベースライン計測に基づく性能改善、仮説と前後計測を繰り返し採用した改善ごとに1コミットする hillclimb、自律実行、複数フェーズ／スタックPR計画などに振り分ける
- 起動時の手順は決定的で、Todoリストを開いてスキル内の原則インデックスを読む、タスクに合うプレイブックの手順をそのままコピーする、段階ごとに他スキルへルーティングする、利用者と保守者向けに unslopped な返信を書く、という流れを踏む
- 既定のモデル編成は fable / sol / grok で、正確に仕様化されたコードは sol、高速な機械的作業は grok、文章と判断は fable へ割り当て、モデル強度に応じた分業を行う
- 目的は生成行数の最大化ではなく逆で、より少なく高品質で検証可能なコードを書くことにある。その信頼を前提に複数エージェントを並行起動する fearless parallelism や、就寝中にCIの不安定さに対処してスタックをマージする夜間自律実行を想定する

## リファレンス

- [plugins/pstack - erickim/plugins - Forgejo](https://git.tla.so/erickim/plugins/src/commit/02c03a9deddad3aef581da053cecf9603b8caba1/pstack)

## 元情報

- https://git.tla.so/erickim/plugins/src/commit/02c03a9deddad3aef581da053cecf9603b8caba1/pstack
