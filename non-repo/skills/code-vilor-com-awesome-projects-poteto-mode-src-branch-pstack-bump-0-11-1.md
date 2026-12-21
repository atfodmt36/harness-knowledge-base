---
title: "awesome-projects/poteto-mode - vilor"
url: "https://code.vilor.com/awesome-projects/poteto-mode/src/branch/pstack/bump-0-11-1"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "AI駆動開発", "AI Slop", "ループエンジニアリング", "コードレビュー", "Cursor"]
source: "auto"
source_name: "code.vilor.com"
added_date: "2026-12-21"
space_id: 215
---

# awesome-projects/poteto-mode - vilor

## 概要

Cursor向けスキル集 pstack と、その中核である /poteto-mode を紹介するリポジトリページ。作者が Meta、Netflix、Cursor や React Compiler での経験を基に、行数を増やすのではなく少なく高品質で検証可能なコードを目指し、複数エージェントを安心して並行させる考え方を掲げる。/setup-pstack でモデルを選んだ後はタスクに応じて16種のプレイブックから手順を選び、関連スキルを呼び出しながら進行する。メインエージェントが推論とレビュー、仕様が明確なコード生成は高速なコードモデル、文章や判断は思考モデルという役割分担も特徴である。

## 要点

- 導入は /add-plugin pstack の後、/setup-pstack で利用モデルを選び、厳密さが必要な作業では冒頭で /poteto-mode を使う。モードは sticky でターン across に維持される
- 呼び出し時の動作は決定的で、Todoリストを開き最初にスキル内の原則インデックスを読み、タスクをプレイブックに照合して手順をそのまま写し、ステップに応じて他のスキルへ振り分ける
- 16種のプレイブックを持つ。例として読取専用の investigation、再現・根本原因特定・実行時証拠による bug fix、ベースライン対比の perf、仮説ループと前後計測・採用ごとに1コミットを行う hillclimb、autonomous run、複数フェーズ／stacked PR向け multi-phase plan がある
- モデル強度で分担する設計で、メインエージェントが推論とレビュー、仕様が精密なコードは高速なコードモデル（既定は Cursor Grok 4.5）、文章と判断は思考モデルが担う
- 目的は LOC 最大化の逆で、より少ないが検証可能な高品質コードを書くこと。これにより複数エージェントを並行起動しても厳密な工学原則が守られるとする fearless parallelism を掲げる
- 成果物の文章は利用者と保守者向けに framed した unslopped な返信とし、全ルールとプレイブックは skills/poteto-mode/SKILL.md に置かれる

## リファレンス

- [awesome-projects/poteto-mode - vilor (pstack)](https://code.vilor.com/awesome-projects/poteto-mode/src/branch/pstack/bump-0-11-1)

## 元情報

- https://code.vilor.com/awesome-projects/poteto-mode/src/branch/pstack/bump-0-11-1
