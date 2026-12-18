---
title: "anthropics/skills — Anthropic公式の Agent Skills 実物と仕様・テンプレート"
url: "https://github.com/anthropics/skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Anthropic公式", "Agent Skills", "SKILL.md", "仕様", "Stars約20万"]
source: "user"
source_name: "GitHub / Anthropic 公式"
added_date: "2026-11-25"
space_id: 9
---

# anthropics/skills — Anthropic公式の Agent Skills 実物と仕様・テンプレート

## 概要

Anthropic公式の Agent Skills 公開リポジトリ（Stars約20万、2026-11-25時点）。スキルとは、指示・スクリプト・リソースのフォルダを Claude が動的に読み込み、専門タスクの遂行を再現可能にする仕組みで、このリポジトリには実例集に加えて Agent Skills の仕様（spec/）とテンプレートが入る。Claude のドキュメント機能を実際に支える docx/pdf/pptx/xlsx スキル（Apache 2.0）も参考実装として公開されている。スキル形式そのものの原典として押さえるべきリポジトリ。

## 要点

- スキルは SKILL.md（name と description の YAML frontmatter＋本文）だけのフォルダから作れる。template-skill が出発点
- Claude Code では /plugin marketplace add anthropics/skills で登録し、document-skills / example-skills を入れる
- 収録スキルは Creative & Design、Development & Technical、Enterprise & Communication、Document Skills の4系統
- 注意書きとして、これはデモ・教育目的の実装であり、実際のClaudeの挙動と異なる場合があると明記されている

## リファレンス

- [リポジトリ](https://github.com/anthropics/skills)
- [Agent Skills 標準（agentskills.io）](https://agentskills.io)

## 元情報

- https://github.com/anthropics/skills
