---
title: "obsidianmd/obsidian-skills — Obsidian公式のAgent Skills集（旧 kepano/obsidian-skills）"
url: "https://github.com/obsidianmd/obsidian-skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Obsidian", "Agent Skills", "公式", "Claude Code", "Codex", "知識管理", "Stars約5.6万"]
source: "user"
source_name: "GitHub / Obsidian 公式（Steph Ango / kepano）"
added_date: "2026-12-04"
space_id: 105
---

# obsidianmd/obsidian-skills — Obsidian公式のAgent Skills集（旧 kepano/obsidian-skills）

## 概要

Obsidian公式のAgent Skills集（Stars約5.6万、2026-12-04時点、MIT）。Obsidian CEOのSteph Ango（kepano）が2026年1月に始め、現在はobsidianmd組織へ移転した。エージェントがObsidian独自形式を知らずに通常のMarkdownとして扱ってしまう問題を、Agent Skills仕様に沿ったスキルで解消する。収録は7スキルで、Obsidian Flavored Markdown、Bases、JSON Canvas、Obsidian CLI、Headless、Defuddle（Webページのクリーン抽出）、Knap（テンプレート描画）を扱う。スキル形式がオープン標準のため、Claude Code、Codex、Cursor、Copilot、Gemini CLI等へ同じ実物を配れる「公式が自社フォーマットの知識をスキルとして配布する」事例。

## 要点

- スキル7種: obsidian-markdown（wikilink・callout・properties等の独自記法）、obsidian-bases（.baseのビュー・フィルタ・数式）、json-canvas、obsidian-cli、obsidian-headless、defuddle、knap
- 導入は各ハーネスの公式経路: Claude Codeは plugin marketplace add obsidianmd/obsidian-skills → install obsidian@obsidian-skills、更新は plugin update の1コマンド
- リポジトリ自体に実行コードはほぼなく、SKILL.mdと参照ファイルで構成される。知識をコードでなくスキルとして配る設計
- 移転の教訓: 旧owner（kepano）のURLやプラグインIDが残っていると導入コマンドがずれるため、現行ownerへの差し替えが必要

## リファレンス

- [リポジトリ（obsidianmd/obsidian-skills）](https://github.com/obsidianmd/obsidian-skills)
- [Agent Skills 標準（agentskills.io）](https://agentskills.io)

## 元情報

- https://github.com/obsidianmd/obsidian-skills
