---
title: "Claude Code のハーネスとは何か"
url: "https://zenn.dev/salt2/articles/571bd944d0cb0d"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Hooks", "自己改善ループ", "ループ・自律実行"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-03"
space_id: 97
---

# Claude Code のハーネスとは何か

## 概要

Claude Codeを単発ではなくプロジェクトに継続投入すると、有限なコンテキストウィンドウとセッションを跨げない記憶という構造的制約が課題になる。本記事はその対策としてのハーネスを、Anthropic公式の広義の定義と、`.claude/`配下のファイル群による狭義の定義に分けて整理する。CLAUDE.mdやRules、Skills、Subagents、Hooksなど7要素が連動し、結果を書き戻すフィードバックループを持つことで初めて自律実行が成立すると説き、`/setup-harness`による自動生成と設計自動化の実装例まで示す。

## 要点

- 狭義のハーネスは `.claude/` 配下のファイル群でClaude Codeをプロジェクト固有の作業環境に整備する設計の総称。広義にはAnthropicがいう『Claudeを呼び出し、ツール呼び出しを関連インフラにルーティングするループ』が該当する
- 構成要素は7種：CLAUDE.md（全体の指示書）、Rules（パス別規約）、Skills（再利用可能なワークフロー）、Subagents（ドメイン特化エージェント）、Settings（実行権限制御）、Hooks（イベント駆動のシェル実行）、Agent Memory（サブエージェントの永続記憶）
- 設計思想は『各構成要素はモデルが自分でできないことの仮定をエンコードしている』こと。有限なコンテキストとセッション終了時の記憶喪失という構造的制約を、ファイルとして文脈を渡すことで補う
- Skillを並べただけでは成立せず、構成要素間に流れがある『連動』と、作業結果や踏んだ地雷をRulesやMemoryへ書き戻す『フィードバックループ』の2条件が必要
- 自律実行の寄与：CLAUDE.md/Rulesで前提を毎回再指示不要にし、Skillで調査→計画→実装→レビューのような手順を一括起動し、Subagentは別ウィンドウで自走して要約のみ返しメインの文脈を清浄に保ち、Settings/Hooksで安全境界を構造的に保証する。人間は設計判断・外部影響操作・ハーネス自体の改変のゲートキーパーに残る
- 効果として記憶の引き継ぎ、Generator-Evaluator型の役割分離（例：code-reviewerにEdit/Writeを渡さず自己評価の甘さを構造で回避）、品質の蓄積が挙げられる。構築の最短経路として `setup-harness-bootstrap.md` から `/setup-harness` スキルを入れ、ハーネス自体を生成させるメタな方法とソリューション設計自動化の実装例も紹介される

## リファレンス

- [Claude Code のハーネスとは何か（Zenn）](https://zenn.dev/salt2/articles/571bd944d0cb0d)
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Anthropic: Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)

## 元情報

- https://zenn.dev/salt2/articles/571bd944d0cb0d
