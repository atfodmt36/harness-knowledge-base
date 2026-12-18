---
title: "microsoft/FreeHand — 判断をモデルに返す最小ハーネス。「殻は薄く」が frontier モデルで勝つ"
url: "https://github.com/microsoft/FreeHand"
category: "概念・基礎"
category_slug: "concepts"
frame: "repositories"
kind: "repo"
tags: ["FreeHand", "Microsoft Research", "AgentOpt", "最小ハーネス", "Bitter Lesson", "bash単一ツール", "コンテキスト自己管理", "Stars約2,500"]
source: "user"
source_name: "GitHub / Microsoft Research（AgentOpt series）"
added_date: "2026-12-06"
space_id: 119
---

# microsoft/FreeHand — 判断をモデルに返す最小ハーネス。「殻は薄く」が frontier モデルで勝つ

## 概要

Microsoft Researchが2026年12月1日の論文（arXiv:2612.02442）とともに公開した最小構成のエージェントハーネス（Stars約2,541、2026-12-06時点、MIT、2026-11-17作成）。約200語の実行説明、単一のbashツール、自分で編集するコンテキスト（ファイルとしての履歴）、毎ターンのコスト・トークン・時間メーターだけを与え、戦略・実行・記憶の判断をすべてモデルに返す。5ベンチマーク・3モデル系統の11設定すべてで各モデルの公式ハーネス（Codex、Claude Code、Gemini CLI）を上回り、平均+5.1点・コスト49%減だったと著者らが報告する一方、低性能モデルでは公式ハーネスが勝つ逆転も示し、「プリセットは弱いモデルの松葉杖、強いモデルの檻」という設計原則を提示する。alphaでサンドボックスなし（コマンドは利用者権限で無確認実行）のため、コンテナやVMでの利用が前提。

## 要点

- 設計は1文: モデルにシェルと自分の記憶とメーターを与え、それ以外はすべてモデルに決めさせる。システムプロンプトは約0.35Kトークンで、主要ハーネスの静的プレフィックス（Codex約15.1K、Claude Code約8.5K等）と対照的
- ツールはbash 1つだけ、タイムアウトもモデルが決める。固定30秒タイムアウトが polling ループを生んだ mini-swe-agent の事例（403コール・$70.77）に対し、FreeHandは24分タイムアウトを設定して42コール・$2.28で完走したと報告
- 記憶はプロバイダ原生形式のファイルとしてディスクに置き、モデル自身が剪定・要約する。固定閾値の自動コンパクションは既定オフ
- 逆転が核心: Terminal-Bench 4 の低位モデルでは Codex が+5.7点、Claude Code が+6.7点と公式ハーネスが勝つ。ハーネスの重さの適否はモデル能力で変わるため、自チームのモデルとタスクで測るべきという示唆
- 注意: 数値はすべて著者自身の実行で独立再現はまだない。サンドボックスも承認プロンプトもなく、安全境界はOS側で自分で引く必要がある

## リファレンス

- [リポジトリ（microsoft/FreeHand）](https://github.com/microsoft/FreeHand)
- [論文 Freehand: The Bitter Lesson Comes to Agent Harnesses（arXiv）](https://arxiv.org/abs/2612.02442)
- [解説: Microsoft's Freehand Strips the Agent Harness Down to Bash（Tao Nhu）](https://www.taonhu.com/blog/microsoft-freehand-minimal-agent-harness-bash-beats-codex-claude-code/)

## 元情報

- https://github.com/microsoft/FreeHand
