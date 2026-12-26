---
title: "ai-mission-manager/agents/pstack/README.md at ef5d3be81777192f01400cbd8dcd7170b3f76813 · pierophp/ai-mission-manager"
url: "https://github.com/pierophp/ai-mission-manager/blob/HEAD/agents/pstack/README.md"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ループエンジニアリング", "自己改善ループ", "AI Slop"]
source: "auto"
source_name: "github.com"
added_date: "2026-12-26"
space_id: 247
---

# ai-mission-manager/agents/pstack/README.md at ef5d3be81777192f01400cbd8dcd7170b3f76813 · pierophp/ai-mission-manager

## 概要

pierophp/ai-mission-managerに取り込まれたpstackのREADMEで、Cursorなどでの実務経験を持つpotetoによるエージェント向けスキル集を紹介する。コード量を増やすのではなく、検証可能な高品質なコードをより少なく書くことを狙い、ハーネスを実務的なエンジニアリングチームのように機能させる。中心となる/poteto-modeは課題に応じて23種のプレイブックを選び、その手順をToDoとして展開しながら必要なスキルへ振り分ける。モデル非依存で複数モデルの強みを組み合わせる使い方も想定され、並列エージェント実行への信頼を高める設計になっている。

## 要点

- pstackはcursor/plugins/pstackのバージョン0.15.5（upstream commit 12d587d）からvendoredされたもので、Meta・Netflix・Cursorでの経験とReact Core Teamでの活動を持つpotetoがCursorで日常的に使うスキル集とされる
- 目的はLOCの最大化の逆で、より少ないが検証可能な高品質コードを書くこと。ハーネスを実務的なエンジニアリングチームのように機能させ、厳密な原則を適用するエージェントを信頼して並列実行できる状態を目指す
- 入口は/poteto-modeで、タスク開始時に使うと要求を読み、プレイブックを選定し、その手順を逐語的にコピーしたToDoリストを開いて、段階に応じて他のスキルへルーティングする
- 23種のプレイブックが用意される。例として調査（読み取り専用の疑問解明）、バグ修正（再現・根本原因特定・実行時証拠による修正と検証）、perf（ベースラインに対する計測と改善）、hillclimb（仮説ループ・前後計測・採用した改善ごとに1コミット）がある
- 長時間タスク向けにautonomous run、自律実行、orchestrate（複数日にわたるstacked PRとサブエージェント群を1つのコーディネータが担う）、autopilot-full（PRごとに1人のオーナーを置き統合まで進め、各ラウンドでswarmの判定を行う）も含まれる
- モデル非依存で、ハーネスごとに異なるフロンティアモデルの強弱を使い分けられる設計で、多くのスキルが複数モデルの長所を活かすmulti-modelワークフローを採用する。アプリはツリーを実行マシンに書き出し、その絶対パスとアプリ生成の役割ファイルをRunプロンプトに含める

## リファレンス

- [pstack README（pierophp/ai-mission-manager）](https://github.com/pierophp/ai-mission-manager/blob/HEAD/agents/pstack/README.md)
- [pierophp/ai-mission-manager](https://github.com/pierophp/ai-mission-manager)

## 元情報

- https://github.com/pierophp/ai-mission-manager/blob/HEAD/agents/pstack/README.md
