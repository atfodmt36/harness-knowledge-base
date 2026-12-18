---
title: "【別枠・概念】Claude Codeで理解する「ハーネス」入門から設計・実践まで（Zenn / shirochan）"
url: "https://zenn.dev/shirochan/articles/7b6f7bb878fe68"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "ハーネス", "Claude Code", "Hooks", "ガードレール", "長時間実行"]
source: "user"
source_name: "Zenn / shirochan"
added_date: "2026-12-03"
space_id: 100
---

# 【別枠・概念】Claude Codeで理解する「ハーネス」入門から設計・実践まで（Zenn / shirochan）

## 概要

Anthropicの公式ドキュメントとエンジニアリングブログを一次資料に、Claude Codeのハーネスを定義・部品・設計・実践まで一気通貫で整理した日本語の入門記事（情報は2026年11月4日時点、Claude Code v2.1.314で確認）。公式用語集の定義「Claudeがモデル、Claude Codeがハーネス」を起点に、指示を非決定的（プロンプト・CLAUDE.md・スキル＝Claudeが決める）と決定的（フック・denyルール・managed settings＝ハーネスが必ず実行する）に分ける基本原則を解説する。後半では長時間実行ハーネス（初期化／コーディングの2エージェント）と生成・評価分離を読み解き、モデル更新で部品を外す「削るハーネス」、Managed Agentsの脳と手の分離、Dynamic workflowsによるタスク別ハーネス生成までをたどる。最後に標準機能だけで小さなハーネスを組み、記憶の引き継ぎ・Stopフックによる完了判定・テスト書き換え禁止の強制を実際に検証している。

## 要点

- 振り分けの原則: 指示は「Claudeが決める非決定的なもの」と「ハーネスが必ずやる決定的なもの」の2種。CLAUDE.mdの1行を強調しても守られないならフックへ移すサイン、逆に好み程度のものはフックから外してClaudeに決めさせる
- フックの要点: Stopフックは終了コード2で停止をブロックし、stderrが「まだ終われない理由」として返る。exit 1ではブロックされない点、連続ブロック8回で上限に達する点、stop_hook_activeで無限ループを避ける点まで実務的に整理
- CLAUDE.mdは短く、コードから分からないことだけ。中でも最も効く1行は検証コマンド（テスト実行方法）。ディレクトリ構成やアーキテクチャ説明はClaudeが自分で読めるので不要
- 「削る」設計: ハーネスの各部品はモデルの弱点への仮定を符号化したもの。Opus 4.5でコンテキストリセットを、4.6でスプリント構成とスプリント毎評価を外したように、モデル更新のたびに部品の前提を見直す
- 実践検証: 機能リスト・progress.md・init.shとclaude -pの新規セッション反復で、記憶なしでも続きから作業できるか、Stopフックで完了を申告任せにしないか、denyとPreToolUseでテスト書き換えを禁止できるかを小さく再現実験した

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/shirochan/articles/7b6f7bb878fe68)
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)

## 元情報

- https://zenn.dev/shirochan/articles/7b6f7bb878fe68
