---
title: "【別枠・実践】ハーネスエンジニアリングのやり方 — 失敗した場所から1つずつ固め、モデルが替われば引く（yoshihiko.tech）"
url: "https://www.yoshihiko.tech/blog/harness-engineering-how-to"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践", "ハーネスエンジニアリング", "Hooks", "ガードレール", "Claude Code", "Codex", "最小構成"]
source: "user"
source_name: "yoshihiko.tech（個人ブログ）"
added_date: "2026-12-02"
space_id: 94
---

# 【別枠・実践】ハーネスエンジニアリングのやり方 — 失敗した場所から1つずつ固め、モデルが替われば引く（yoshihiko.tech）

## 概要

Claude Code と Codex の外側に自分で足すハーネスを、どういう順序で構築し、どう引き算していくかを手順化した日本語の実践記事（公開リポジトリなし）。主張は「戻せない操作だけを最初に止め、あとは素のまま任せて、観測した失敗の場所にだけ手当てを1つずつ足す」。守らせたいことを、お願い（AGENTS.md・skills）／検査（lint・テスト・hooks・CI）／遮断（deny・sandbox・managed settings）の3層に振り分ける設計法と、手順0〜6の導入順序、モデルが替わるたびに足した部品を見直して引く運用までを、設定例つきで具体的に書く。作り込み型のハーネス（ECCやgstack等）とは対極の、最小から育てる立場の原典として読める。

## 要点

- 3層の振り分け基準は2つの問い: 「間違えたら戻せるか」「正しいかどうかを機械で判定できるか」。戻せなくて機械判定できるものは遮断、戻せて機械判定できるものは検査、機械判定できないものはお願いか人の確認に置く
- 大事なルールは2回書く: 理由を伝える案内（AGENTS.md）と、案内を無視されても同じ判定を返す検査（deny・CI）の両方に置く
- 遮断にも強弱がある: permissions の deny と hooks は呼び出しの中身を見るため書き方を変えられると抜けられる。抜けられないのは OS 層の sandbox、利用者が上書きできない managed settings、手元の外で回る CI
- 手順は0〜6: 0=戻せない操作（push・公開・秘密情報・削除）を permissions と sandbox で先に止める、1=隔離環境で素のまま任せ失敗を1行ずつ記録（完了条件 done_when だけは先に書く）、2=AGENTS.md には罠だけ書き手順は skills へ、3=決定的な検査を hooks でつなぐ、4以降=記録を見て緩める・繰り返す指摘を仕組み化・効かない部品を引く
- 検査は「届いているか」を数える: 評価runの事例ではベンチマークのサマリーがエージェントに届いていたのは249回中16回（6.4%）で、PostToolUse hook 経由に変えると98.3%になった。仕組みを足したら到達率を測るべきという教訓
- 引き算の規律: 足すだけのハーネスはモデルが替わるたびに古くなる。核（権限と境界・検査・固有の規約）を小さく保ち、モデル更新時と数か月に一度、見直して引く

## リファレンス

- [原典（yoshihiko.tech）](https://www.yoshihiko.tech/blog/harness-engineering-how-to)

## 元情報

- https://www.yoshihiko.tech/blog/harness-engineering-how-to
