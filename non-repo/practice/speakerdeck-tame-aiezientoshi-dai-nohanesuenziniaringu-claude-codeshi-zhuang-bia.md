---
title: "AIエージェント時代のハーネスエンジニアリング Claude Code実装編"
url: "https://speakerdeck.com/tame/aiezientoshi-dai-nohanesuenziniaringu-claude-codeshi-zhuang-bian"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "AI駆動開発", "Hooks", "ガードレール", "Claude Code", "スキル"]
source: "auto"
source_name: "speakerdeck.com"
added_date: "2026-12-12"
space_id: 151
---

# AIエージェント時代のハーネスエンジニアリング Claude Code実装編

## 概要

Claude Codeを対象に、AIエージェントの自律性と安全性を両立させるハーネスエンジニアリングを、ファイルで実装する5層構成として解説したスライド資料。コンテキスト管理、アーキテクチャ制約とガードレール、品質評価とフィードバックを3つの柱とし、ルール、コンテキスト、フック、コマンド・スキル、エージェント・MCPの各層に対応付ける。CLAUDE.mdやMEMORY.md、hooks、skills、agentsといった成果物はClaudeとの対話でも生成できるとし、エンジニアの役割をコード記述からAIを動かす環境の設計へ移すことを提案する。

## 要点

- ハーネスの3本柱は、精選した仕様・状態だけを渡すコンテキスト管理、やってはいけない操作を機械的に止めるアーキテクチャ制約とガードレール、テストや評価用AIによる品質評価と多角的フィードバック
- 第1層ルール層・第2層コンテキスト層：第1層はCLAUDE.mdで行動原則・技術スタックを、.claude/settings.jsonで権限を固定し、第2層はmemory/MEMORY.mdでセッションを跨ぐ記憶とagents/*.md側の局所文脈を分離する
- 第3層フック層：settings.jsonのhooksとcheck_*.pyでツール実行前後を検査し、Bash実行前にrm -rfや--forceを含む操作をブロックする例や、PostToolUseによる出力検証を示す
- 第4層コマンド・スキル層：繰り返し作業を.claude/commands/*.mdや.claude/skills/*/SKILL.mdに型化する。例としてリサーチ→執筆→校正→投稿の各段階で承認を挟む/draftスキルを挙げる
- 第5層エージェント・MCP層：Planner／Generator／Evaluatorのように役割を分け、レビュー担当を生成担当から分離しつつ、MCPで外部ツール連携を統合管理する
- 成果物は対話でも作れる：/initでCLAUDE.mdの雛形生成、危険コマンド遮断フックの依頼でcheck_dangerous.py生成とsettings.json更新など、コードを書かず意図を伝えてファイル化する手順を示す

## リファレンス

- [AIエージェント時代のハーネスエンジニアリング Claude Code実装編（Speaker Deck）](https://speakerdeck.com/tame/aiezientoshi-dai-nohanesuenziniaringu-claude-codeshi-zhuang-bian)
- [スライドで引用されたAgent Harness解説（philschmid.de）](https://www.philschmid.de/agent-harness-2026)

## 元情報

- https://speakerdeck.com/tame/aiezientoshi-dai-nohanesuenziniaringu-claude-codeshi-zhuang-bian
