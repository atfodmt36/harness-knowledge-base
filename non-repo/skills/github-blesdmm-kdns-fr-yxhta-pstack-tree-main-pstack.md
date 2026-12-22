---
title: "pstack/pstack at main · yxhta/pstack"
url: "https://github.blesdmm.kdns.fr/yxhta/pstack/tree/main/pstack"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "AI駆動開発", "ループエンジニアリング", "コードレビュー", "Cursor", "検証"]
source: "auto"
source_name: "github.blesdmm.kdns.fr"
added_date: "2026-12-22"
space_id: 222
---

# pstack/pstack at main · yxhta/pstack

## 概要

pstackは、Meta・Netflix・Cursorでの経験とReact Core Teamでの活動を持つpoteto氏が日常的に使うスキル群をCursor向けプラグインとして公開したもので、単一エージェントを実質的なエンジニアリングチームとして動かすことを狙う。中心となる `/poteto-mode` が依頼に応じて23種のプレイブックを選択し、調査・バグ修正・性能改善・PRのマージ支援・自律実行などを必要なスキルで遂行する。コード量ではなく検証可能性と品質を優先し、モデルごとの得意分野に応じた作業分担と並列実行を前提に設計されている。

## 要点

- 目的はLOCの最大化の逆で、量を減らしつつ高品質で検証可能なコードを書くこと。深く任せられるエージェントへの信頼を前提に、複数エージェントの並列実行（fearless parallelism）を可能にする
- 入口は `/poteto-mode`。依頼を読み、23種のプレイブックから適切なものを選び、必要な他のスキルを段階に応じて自動で呼び出す設計
- 代表的なプレイブック：investigation（読み取り専用の調査）、bug fix（再現→根本原因→実行時証拠による修正・検証）、perf（ベースラインに対する計測と改善）、hillclimb（仮説→前後計測を繰り返し、受理した改善ごとに1コミット）
- マージ支援も含む：babysitは競合・レビュースレッド・CI対応でPR／スタックをマージ可能状態へ導き、shippingはグリーンなスタックを独立検証してから下から順にランドする
- モデル分担が既定で組み込まれる：コード委任（機能追加・リファクタリング・バグ修正・perf・hillclimb）はGrok、最も難しい変更・文章・判断はOpus 5.5へ割り当て、既定パネルはOpus 5.5／Grok
- 導入は `/add-plugin pstack` の後 `/setup-pstack` で推論予算とモデルを選び、迷った場合は `/poteto-help` や初回タスク向けガイドでセットアップから検証・夜間自律実行までを確認できる

## リファレンス

- [yxhta/pstack - GitHub](https://github.com/yxhta/pstack)
- [候補ページ: pstack/pstack at main](https://github.blesdmm.kdns.fr/yxhta/pstack/tree/main/pstack)

## 元情報

- https://github.blesdmm.kdns.fr/yxhta/pstack/tree/main/pstack
