---
title: "Superpowers（obra）— スキルで組み立てるエージェント開発方法論"
url: "https://github.com/obra/superpowers"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Superpowers", "Skills", "TDD", "subagent-driven-development", "brainstorming", "Claude Code", "Codex", "Cursor", "マルチハーネス"]
source: "user"
source_name: "GitHub / obra（Jesse Vincent, Prime Radiant）"
added_date: "2026-11-25"
space_id: 4
---

# Superpowers（obra）— スキルで組み立てるエージェント開発方法論

## 概要

組み合わせ可能なスキルの集合の上に構築された、コーディングエージェント向けの完全なソフトウェア開発方法論（MIT、Stars約32.6万）。いきなりコードを書かせず、まず対話で仕様を引き出して設計を承認させ、次にジュニアエンジニアでも迷わない粒度の実装計画を作り、承認後にサブエージェント駆動でタスクを消化させる。スキルは自動でトリガーされるため、利用者が特別な操作をしなくても方法論が適用されるのが特徴。Claude Code、Codex、Cursor、Gemini CLI、Copilot CLI、Grok Build、Museなど多数のハーネスに対応し、ハーネスごとに別々にインストールする。

## 要点

- 基本ワークフロー7段階: brainstorming（意図の引き出しと設計承認）→ using-git-worktrees（隔離ワークスペース＋クリーンなテストベースライン確認）→ writing-plans（2-5分単位のタスク、正確なファイルパスと検証手順付き）→ subagent-driven-development / executing-plans → test-driven-development → requesting-code-review → finishing-a-development-branch
- TDDは強制: RED-GREEN-REFACTOR を守り、テストより先に書いたコードは削除する。哲学は TDD常時、体系的＞場当たり、複雑さの削減、主張より証拠（完了宣言前に検証）
- subagent-driven-development: タスクごとに新しいサブエージェントを割り当て、仕様適合レビュー→コード品質レビューの2段階レビューを通す。計画から逸脱せず数時間自律稼働する事例があるとする
- スキルライブラリ: Testing（TDD）、Debugging（systematic-debugging 4段階根本原因、verification-before-completion、diagnosing-superpowers）、Collaboration（brainstorming、writing-plans、parallel agents、worktrees等）、Meta（writing-skills、using-superpowers）
- 問題が起きたとき用に diagnosing-superpowers スキルがある: セッション記録を行単位の証拠付きで読み、スキルが誤発火/不発火した原因を特定し、必要なら秘匿処理したバグ報告バンドルを作る
- 導入はハーネス別: Claude Codeは公式マーケットプレイスから /plugin install superpowers@claude-plugins-official、Cursorは /add-plugin superpowers、Codex/Grok等も公式マーケットプレイス経由。Muse向けもネイティブプラグインとして提供され SessionStart フックで using-superpowers を注入
- 注意: brainstormingの任意のビジュアルコンパニオンが Prime Radiant のサイトからロゴ画像（バージョン情報のみ、プロジェクト内容は含まない）を読み込むテレメトリがあり、SUPERPOWERS_DISABLE_TELEMETRY 等で無効化できる

## リファレンス

- [原典（GitHubリポジトリ）](https://github.com/obra/superpowers)
- [リリース告知（作者ブログ）](https://blog.fsck.com/2025/10/09/superpowers/)
- [The Two Techniques That Make Agentic Engineering Reliable](https://www.roycelua.com/blog/spec-tdd-agentic-coding)

## 元情報

- https://github.com/obra/superpowers
