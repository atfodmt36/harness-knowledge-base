---
title: "0xff-ai/ael — コードに結びついた機械検証可能な仕様言語AEL（Agentic Engineering Language）"
url: "https://github.com/0xff-ai/ael"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["仕様駆動開発", "ガードレール", "Hooks", "静的解析", "ドリフト検出", "KCL", "Stars約610"]
source: "auto"
source_name: "GitHub / 0xff-ai"
added_date: "2026-12-27"
space_id: 257
---

# 0xff-ai/ael — コードに結びついた機械検証可能な仕様言語AEL（Agentic Engineering Language）

## 概要

リポジトリの意図・アーキテクチャ・振る舞い・設計判断を、ソースコードに結びついた機械検証可能な形で表現するオープンな仕様言語「AEL（Agentic Engineering Language）」とそのCLI（Stars約610、Forks約38、2026-12-27時点、Apache-2.0、Rust製）。2026-12-02に作成され12-10の公開から1週間で約500スターを集めた新興プロジェクトで、仕様は .ael/ 配下にコードと一緒にバージョン管理される。型付きのKCLオーバーレイとしてコンポーネント、境界、不変条件、設計判断をファイルglob、ASTシンボル、テスト検証器に束縛し、Markdown仕様書中心のSpec KitやOpenSpecと異なり「仕様とコードのドリフトをLLMなしで機械検出する」点が核になる。

## 要点

- ael check は仕様とソースのASTを決定的に比較し（LLM呼び出しゼロ）、壊れた境界、変わったシグネチャ、欠けたアンカー、束縛テストの変更を報告する。禁止依存に触れると、根拠となった設計判断と修正方針まで表示する
- 編集前には ael contract <file> で、そのファイルに効く所有コンポーネント、禁止import、設計判断、検証器をエージェントへ提示する。ガイドとセンサーを同じ仕様から生成する設計
- ael hook install claude-code や git-pre-commit でチェックをフック化でき、ael setup はエージェント向けスキル（understand/init/edit/code）を導入して仕様の起草・改訂を支援する
- 公式サイトにはSQLite、Redis、Tokio、Preactの実仕様と対話図が公開され、大規模既存コードベースへの適用例を確認できる。対応言語はRust、TypeScript、C（Go、Pythonは実験的）

## リファレンス

- [リポジトリ（0xff-ai/ael）](https://github.com/0xff-ai/ael)
- [AEL公式サイト・ドキュメント](https://ael.sh)

## 元情報

- https://github.com/0xff-ai/ael
