---
title: "android/skills — Google公式の Android 開発エージェントスキル集"
url: "https://github.com/android/skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Android", "モバイル", "Google公式", "Agent Skills", "Android CLI", "Jetpack Compose", "Stars約1.1万"]
source: "user"
source_name: "GitHub / Google（Android公式）"
added_date: "2026-11-25"
space_id: 28
---

# android/skills — Google公式の Android 開発エージェントスキル集

## 概要

Google公式の Android 開発向けエージェントスキル集（Stars約1.1万、2026-11-25時点、Apache-2.0）。Agent Skills のオープン標準に沿った SKILL.md 形式で、CameraX、Jetpack Compose、Navigation、Wear、TV、XR、Play、セキュリティ、テスト環境構築など領域別のスキルを収める。方針が明確で、評価で LLM が実際に弱い領域に絞って作り、既に得意な基本作法（Composeの定石など）は対象外にしている。導入は Android CLI（android skills add）か、Claude Code / Codex のプラグインとして。

## 要点

- プラットフォーム公式がスキルを出す時代の代表例: ベストプラクティスの正本（developer.android.com）をエージェントが読める形に変換して配る
- スキルの選定基準が実務的: 「評価で LLM が下回るユースケース」に集中し、得意な領域には作らない
- 配布は Android CLI 経由でエージェント別ディレクトリへ。更新も android skills update で追随できる
- iOSからAndroidへの移行スキル（migration/ios-to-android）など、移植作業の型も含む

## リファレンス

- [リポジトリ](https://github.com/android/skills)
- [公式ドキュメント: Android skills](https://developer.android.com/tools/skills)
- [Android Skills Mcp](https://www.findskills.org/zh/skills/skydoves-android-skills-mcp)

## 元情報

- https://github.com/android/skills
