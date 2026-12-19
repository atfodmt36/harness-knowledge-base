---
title: "Codex harness: AGENTS.md, skills, hooks and sandbox · Planisphere"
url: "https://www.planisphere.ooo/harnesses/codex"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "Hooks", "PreToolUse", "PostToolUse", "ガードレール"]
source: "auto"
source_name: "www.planisphere.ooo"
added_date: "2026-12-19"
space_id: 203
---

# Codex harness: AGENTS.md, skills, hooks and sandbox · Planisphere

## 概要

Planisphereによる、OpenAI Codexをハーネスとして整理した解説ページ。Codex CLIの背後にあるエージェントループと、スレッド管理・設定認証・ツール実行といったハーネスの構成要素をOpenAIの説明に基づいて示す。あわせてAGENTS.mdの指示チェーンの構築順序と優先順位、スキルの配置場所と形式、Hooksのイベント分類を具体的にまとめ、他エージェントとの共通形式にも触れている。

## 要点

- Codexハーネスは全Codex体験の基盤となる中核のエージェントループと実行ロジックであり、CLIを通じて提供される。保持する要素としてスレッドのライフサイクルと永続化、設定と認証、ツール実行と拡張が挙げられ、ループはユーザー・モデル・ツール間のやり取りを統括する
- AGENTS.mdの指示チェーンは実行開始時に一度だけ構築される。まずCodexホーム（既定は~/.codex、CODEX_HOMEで変更可）でAGENTS.override.mdを優先し、なければAGENTS.mdを読む
- 次にプロジェクトルート（通常はGitルート）から起動フォルダまで降順に、各ディレクトリでAGENTS.override.md、AGENTS.md、project_doc_fallback_filenamesのフォールバック名の順に最大1ファイルだけを取り込む。ルート側から連結され空白行で結ばれるため、起動フォルダに近いファイルが後に現れて優先される
- チェーンへの追加は合計サイズがproject_doc_max_bytes（既定32 KiB）に達すると停止する。AGENTS.mdはCodex専用ではなく単純なオープン形式であり、Claude Codeも独自のルールで読む
- スキルはSKILL.mdと任意のスクリプト・参照資料を含むディレクトリで、SKILL.mdにはnameとdescriptionが必須。オープンなエージェントスキル標準に基づき、リポジトリ用は作業ディレクトリからルートまでの各.agents/skills、ユーザー用は$HOME/.agents/skillsが走査される
- Hooksはエージェントループ中にスクリプトやMCPツールを実行する拡張フレームワークで、PreToolUse、PermissionRequest、PostToolUse、PreCompact、PostCompact、UserPromptSubmit、SessionStart、SubagentStart、SubagentStop、Stop、PreModelRequest、PostModelRequest、Interrupt、SessionEndなどのイベントが分類されている

## リファレンス

- [Codex harness: AGENTS.md, skills, hooks and sandbox · Planisphere](https://www.planisphere.ooo/harnesses/codex)

## 元情報

- https://www.planisphere.ooo/harnesses/codex
