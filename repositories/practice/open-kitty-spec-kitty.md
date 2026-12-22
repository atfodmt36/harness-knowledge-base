---
title: "open-kitty/spec-kitty — 仕様駆動開発をワークパッケージとworktree分離で回すCLI"
url: "https://github.com/open-kitty/spec-kitty"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["仕様駆動開発", "SDD", "ワークパッケージ", "git worktree", "ガードレール", "AI駆動開発", "Stars約1,800"]
source: "auto"
source_name: "GitHub / open-kitty"
added_date: "2026-12-22"
space_id: 223
---

# open-kitty/spec-kitty — 仕様駆動開発をワークパッケージとworktree分離で回すCLI

## 概要

仕様駆動開発（SDD）をリポジトリ内完結で回すオープンソースCLI（Stars約1,800、2026-12-22時点、MIT、Python）。spec → plan → tasks → next → review → accept → merge の流れで、仕様・計画・ワークパッケージ・受け入れ条件・レビュー状態・マージ判断をすべてGitリポジトリ内に保持する。実装はワークパッケージ単位に分離されたgit worktreeで並列実行でき、ブランチの混乱を避けながら複数エージェントを協調させる。Spec KitやOpenSpecと同じSDD系譜だが、ワークパッケージのライフレーン管理とガバナンス（監査証跡つきのaccept/merge）を repo 内に置く点が特徴。安定版は3.1系、4.0系はRC（4.0.0rc9）で、対応エージェントはClaude Code、Codex、Cursor、Gemini、Copilot、Windsurf、OpenCodeなど多岐にわたる。

## 要点

- 仕様・計画・タスク・レビュー状態・マージ判断を kitty-specs/ 以下にリポジトリネイティブで保持し、正本をリポジトリに置く
- ワークパッケージに planned / in_progress / for_review / approved / done 等のライフレーンがあり、進捗は `spec-kitty agent tasks status` で機械可読に取得できる
- 各ワークパッケージは分離されたgit worktree（.worktrees/）で実行され、複数エージェントの並列実装がブランチ競合なく進む
- review → accept → merge のゲートと監査証跡を標準フローに組み込み、人間が意図・設計・受け入れ条件を決め、エージェントが追跡可能な範囲で実装する設計
- ミッション単位のレトロスペクティブ記録と横断サマリがあり、実行の学びを次のミッションへ戻す仕組みを持つ

## リファレンス

- [リポジトリ（open-kitty/spec-kitty）](https://github.com/open-kitty/spec-kitty)
- [PyPI: spec-kitty-cli](https://pypi.org/project/spec-kitty-cli/)
- [Spec Kit Alternatives: 6 Spec-Driven Tools Compared（SpecPilot）](https://SpecPilot.dev/blog/spec-kit-alternatives)

## 元情報

- https://github.com/open-kitty/spec-kitty
