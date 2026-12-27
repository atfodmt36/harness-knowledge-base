---
title: "tw93/Waza — エンジニアの習慣を8つのスキルにしたプレイブック集"
url: "https://github.com/tw93/Waza"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["スキル", "プレイブック", "Claude Code", "Codex", "コードレビュー", "デバッグ", "Stars約7,800"]
source: "auto"
source_name: "GitHub / tw93"
added_date: "2026-12-27"
space_id: 256
---

# tw93/Waza — エンジニアの習慣を8つのスキルにしたプレイブック集

## 概要

開発者tw93の日常的なエンジニアリング習慣を、AIコーディングエージェントが実行できる8つのスキルに落とし込んだリポジトリ（Stars約7,800、Forks約440、2026-12-27時点、MIT）。各スキルはSKILL.mdに加えて参照資料、補助スクリプト、実失敗から得た注意点を持つフォルダ構成で、Claude Code、Codex、Cursor等が共有する ~/.agents/skills へ一度入れれば複数エージェントから使える。計画、UI構築、差分レビュー、根本原因デバッグ、文章推敲、調査、読み取り、エージェント設定の監査という、ハーネスの「ガイド」側を小さく実践的に揃えた部品集である。

## 要点

- 8スキルは /think（着手前の設計圧力テストと実装可能な計画）、/ui（スクリーンショット駆動のUI反復）、/check（マージ／リリース前の差分レビューと検証）、/hunt（修正前に根本原因を確定する系統的デバッグ）、/write、/learn（6フェーズ調査）、/read、/health（エージェント設定の監査）
- インストールは npx skills add tw93/Waza -a claude-code codex cursor -g -y。共有スキルディレクトリに1コピー置き、Claude Codeはシンボリックリンクで取り込むマルチエージェント前提の配布
- 各スキルは1つの仕事に絞り、発動条件・レッドライン・結果の検証方法を明記する設計。300回以上の実セッションで磨かれたとされる
- 汎用的な習慣だけを収録し、プロジェクト固有の知識は入れない方針。個人ハーネスを小さく保つ実例として、巨大スキル集との対比材料になる

## リファレンス

- [リポジトリ（tw93/Waza）](https://github.com/tw93/Waza)

## 元情報

- https://github.com/tw93/Waza
