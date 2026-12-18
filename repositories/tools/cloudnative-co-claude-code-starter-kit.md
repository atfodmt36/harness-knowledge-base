---
title: "claude-code-starter-kit（cloudnative-co）— ワンコマンドで揃う Claude Code 開発環境"
url: "https://github.com/cloudnative-co/claude-code-starter-kit"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["Claude Code", "スターターキット", "hooks", "Safety Net", "エージェント", "ウィザード", "プロファイル"]
source: "user"
source_name: "GitHub / cloudnative-co（株式会社クラウドネイティブ）"
added_date: "2026-11-25"
space_id: 3
---

# claude-code-starter-kit（cloudnative-co）— ワンコマンドで揃う Claude Code 開発環境

## 概要

Claude Codeを初めて使う人でもワンコマンドで実務レベルの開発環境を再現できるセットアップキット（MIT、Stars約156、Releases 93）。株式会社クラウドネイティブ代表・齊藤愼仁氏が普段使っている環境をそのまま再現する内容で、対話型ウィザードに答えるだけでエージェント・ルール・コマンド・スキル・フック・プラグインが一括導入される。macOSは curl ワンライナー、Windowsは PowerShell＋WSL2 に対応し、非対話モードやMDM一括配布（macOS）もある。ハーネス観点では「個人の良い設定を、チーム全員が同じ形で再現できる配布物にした」事例。

## 要点

- 3プロファイル: Minimal（エージェント＋ルールのみ）、Standard（＋コマンド・スキル・主要フック・プラグイン5個、おすすめ）、Full（全フック＋プラグイン15個＋Codex Plugin＋Ghostty）
- 中身: 専門エージェント9種類（planner/architect/tdd-guide/code-reviewer/security-reviewer/build-error-resolver/e2e-runner/refactor-cleaner/doc-updater）、スラッシュコマンド21個（/plan /tdd /verify /checkpoint /handover /research 等）
- フック12個が安全装置: Safety Net（git reset --hard、rm -rf、force push 等の破壊的コマンドを PreToolUse でブロック、STRICT時はパース不能も fail-closed）、自動フォーマット、PR作成ログ、ドキュメントサイズガード等
- 自動アップデート: SessionStart/SessionEnd フックで新版を検知しバックグラウンド更新。ユーザー設定は 3-way merge で保持、lockで二重実行防止、dirty時はスキップして案内、失敗時はバックアップからの復旧案内
- ネイティブファイルツール用フックが興味深い: auto/bypassPermissions 時に注入される Bash優先指示（CLAUDE_CODE_THRIFTY_SONIC）で Read/Edit/Write 系フック・paths付きRules・rewind が無音で効かなくなる問題を、env=0 で解除してハーネスを守る
- スキル2種も同梱: 日本語業務文書の意味品質を守る cloudnative-writing-baseline（事実を作らない・確度を変えない）と、Defuddleで本文抽出してから読む web-content-extraction（SSRF多層防御付き）
- セキュリティは4層（常時ガードレール rules+permissions+safety-net／自動レビュー security-guidance／単発 /security-review／深掘り claude-security）で役割分担。ただし claude-security は『スキャン済み＝安全ではない』と明記

## リファレンス

- [原典（GitHubリポジトリ）](https://github.com/cloudnative-co/claude-code-starter-kit)
- [English README](https://github.com/cloudnative-co/claude-code-starter-kit/blob/main/README.en.md)
- [更新履歴 CHANGELOG](https://github.com/cloudnative-co/claude-code-starter-kit/blob/main/CHANGELOG.md)
- [関連: Superpowers（Fullプロファイルに同梱されるスキルシステム）](https://github.com/obra/superpowers)

## 元情報

- https://github.com/cloudnative-co/claude-code-starter-kit
