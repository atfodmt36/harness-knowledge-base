---
title: "multica-ai/andrej-karpathy-skills — Karpathyの指摘を4原則の CLAUDE.md／スキルにした行動ガイドライン"
url: "https://github.com/multica-ai/andrej-karpathy-skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Karpathy", "CLAUDE.md", "行動ガイドライン", "AI Slop防止", "過剰実装の抑制", "目標駆動実行", "Claude Code", "Stars約23.9万"]
source: "user"
source_name: "GitHub / multica-ai（Andrej Karpathyの観察が原典）"
added_date: "2026-12-05"
space_id: 111
---

# multica-ai/andrej-karpathy-skills — Karpathyの指摘を4原則の CLAUDE.md／スキルにした行動ガイドライン

## 概要

Andrej Karpathy が指摘した LLM コーディングの失敗パターン（勝手な前提、過剰な複雑化、無関係なコードへの副作用、検証なき完了）を抑えるための行動ガイドライン集（Stars約23.9万、2026-12-05時点、MIT）。中身は単一の CLAUDE.md と同内容のスキル（skills/karpathy-guidelines）で、4原則だけに絞っているのが特徴。プラグイン形式で Claude Code に入れるほか、プロジェクトごとの CLAUDE.md への追記や Cursor ルールとしても使える。プロセスを所有する大型フレームワークとは対極の「最小の指示で失敗モードだけを潰す」アプローチ。

## 要点

- 4原則: (1)Think Before Coding（前提を明示し、曖昧なら聞き、トレードオフを出す） (2)Simplicity First（頼まれた範囲だけ、単回利用の抽象化や不要な柔軟性を作らない） (3)Surgical Changes（触るのは必要な箇所だけ、既存スタイルに合わせ、自分の変更で出た孤児だけ片付ける） (4)Goal-Driven Execution（命令を検証可能な成功条件に変換し、テストで確認できるまでループする）
- 効き目の判定基準も明記: 差分に不要な変更が減る、過剰実装による書き直しが減る、確認質問が実装後でなく前に来る、PRが小さくクリーンになる
- トレードオフを自覚的に記載: 速度より慎重さに寄せる設計で、些細な修正では過剰にならないよう判断で使い分ける前提
- 注意: README内のプラグイン導入手順は forrestchang 版リポジトリへの参照を含む。導入時は参照先を確認すること

## リファレンス

- [リポジトリ](https://github.com/multica-ai/andrej-karpathy-skills)

## 元情報

- https://github.com/multica-ai/andrej-karpathy-skills
