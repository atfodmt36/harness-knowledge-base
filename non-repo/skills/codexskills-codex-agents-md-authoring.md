---
title: "AGENTS.md Skill for Codex: Write Lean Project Rules"
url: "https://codexskills.dev/skills/codex/agents-md-authoring/"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "service"
tags: ["AGENTS.md", "ハーネス", "AI駆動開発", "Codex", "スキル", "ガードレール"]
source: "auto"
source_name: "codexskills.dev"
added_date: "2026-12-13"
space_id: 157
---

# AGENTS.md Skill for Codex: Write Lean Project Rules

## 概要

Codex向けスキルagents-md-authoringの紹介ページで、リポジトリ固有で無駄のないAGENTS.mdを作成・引き締める手順を提供する。リポジトリの実態を調査し、候補コマンドをすべて実行検証したものだけを載せることで、/initが推測した動かない指示に従ってしまう問題を防ぐ。インストールはcurl経由のPOSIXスクリプトで~/.agents/skills/agents-md-authoring/へ配置され、$agents-md-authoringや/skillsから呼び出せる。作成後は読み込み確認とサイズ確認まで含めて検証する点が特徴である。

## 要点

- Codexがlockfile、スクリプト、CIワークフローを棚卸しし、候補となるコマンドをすべて実際に実行してからAGENTS.mdに書く。推測で書かれた失敗するコマンドを残すことが、防止すべき典型的な失敗とされる
- 記載内容はCodexが自力では誤る点に限定する：正確なビルド／テスト／Lintコマンド、コードから自明でない規約、硬い境界、完了の定義。コード・README・Linterが既に強制していることの再掲は避ける
- 短く、リポジトリ固有で、検証可能であることを品質基準とし、32 KiBのproject_doc_max_bytes予算を十分に下回るサイズに収める
- 読み込み経路を前提に設計する：Codexは実行ごとに一度だけ命令チェーンを構築し、CODEX_HOMEのグローバルファイル（~/.codex/AGENTS.override.md、なければ~/.codex/AGENTS.md）の後にプロジェクトルートから作業ディレクトリまでの各階層のファイルを読む
- 検証手順はcodex debug prompt-inputでファイル固有の行が実際に読み込まれたことを確認し、記載された全コマンドを実行し、合計サイズが予算内かを確認すること
- 適用場面はAGENTS.mdが未整備、Codexがパッケージマネージャやテストコマンドを繰り返し誤る、既存ファイルが長大・陳腐化・矛盾している場合。モノレポの階層別上書きや他ツールからの移行は別スキル（agents-md-monorepo、codex-migration-guide）を使う

## リファレンス

- [AGENTS.md Skill for Codex: Write Lean Project Rules](https://codexskills.dev/skills/codex/agents-md-authoring/)
- [codexskills.dev install.sh](https://codexskills.dev/install.sh)

## 元情報

- https://codexskills.dev/skills/codex/agents-md-authoring/
