---
title: "karamage/cc-harness-studio — ハーネスを設計・配線・模擬・検証する統合スタジオ"
url: "https://github.com/karamage/cc-harness-studio"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["cc-harness-studio", "ハーネス設計", "Hooks", "ガードレール", "コンテキスト", "ループ", "Claude Code", "Stars約22"]
source: "user"
source_name: "GitHub / karamage"
added_date: "2026-12-14"
space_id: 167
---

# karamage/cc-harness-studio — ハーネスを設計・配線・模擬・検証する統合スタジオ

## 概要

自律型AIハーネスの設計・配線・シミュレーション・検証を一体で行うスタジオ（Stars約22、2026-12-14時点、MIT、Releases 4件）。リポジトリ内のMarkdown・JSON・スクリプトを単一の Unified Harness Graph IR に読み込み、エージェントの視覚的な配線、コンテキストのトークン予算の模擬、自律ループのコンパイル、決定論的ガードレールのテストを可能にする。成果物は独自DBでなく AGENTS.md、CLAUDE.md、.claude/**、.mcp.json、.harness/** といった Git ネイティブな標準ファイルへ戻るためロックインがない。macOSネイティブアプリ、ローカルWeb Studio、CI向けヘッドレスCLIの3形態がある。

## 要点

- ハーネスを5つの歯車（コンテキスト階層、スキル+スクリプト+MCPの能力束、役割分離サブエージェント、上限つき自律ループ、hooksと権限による決定論的ガードレール）の噛み合いとして設計する
- System Topology Canvas: 5レーン上で配線し、壊れた@import、孤立スキル、過剰権限エージェント、壊れたhookをその場で診断表示する
- Guardrails & Hook Pipeline: SessionStartからStopまでの6段階を可視化し、模擬JSONでhookを試すサンドボックス型テストベンチ（exit 0かexit 2か）を持つ
- Soft-to-Hard Compiler: AGENTS.md/CLAUDE.md内の自然言語の禁止・必須事項を走査し、hookで強制されていないものを実行可能なシェルhookへ変換する
- Context Stack Simulator: ファイルパスとタスク例から読み込み順とトークン内訳を示し、AGENTS.mdとCLAUDE.mdの重複検出と統合提案も行う
- Loop Studio: max_iterationsやexit_conditionを持つLoopFrameを、スラッシュコマンドと検証ゲートスクリプト、Stop hook配線へコンパイルする

## リファレンス

- [リポジトリ（karamage/cc-harness-studio）](https://github.com/karamage/cc-harness-studio)
- [公式サイト（ブラウザで試せるシミュレータ）](https://karamage.github.io/cc-harness-studio/)

## 元情報

- https://github.com/karamage/cc-harness-studio
