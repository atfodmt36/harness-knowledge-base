---
title: "yuxiaowang-520/harness-craft · Developer tools Agent Skill | MCPMarkets"
url: "https://mcpmarkets.com/en/skills/yuxiaowang-520-harness-craft"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ガードレール", "Claude Code", "Codex"]
source: "auto"
source_name: "mcpmarkets.com"
added_date: "2026-12-10"
space_id: 140
---

# yuxiaowang-520/harness-craft · Developer tools Agent Skill | MCPMarkets

## 概要

Claude CodeとCodex向けのハーネス構築リポジトリharness-craftを紹介するページ。エージェント開発の失敗要因をモデルの知能ではなくシステムの不安定性と捉え、単発のプロンプト技巧ではなく、深さのためのスキル、直感的な判断を支える常時適用ガードレール、納品の証跡を組み合わせた工学的なシステムへの転換を提案する。最小構成のflagshipプロファイルで永続的コンテキスト、長時間実行、制御された協働、学習の蓄積を揃え、プラットフォーム間の規約ファイルの違いはインストーラが吸収する。

## 要点

- エージェント駆動開発の最大の失敗要因をモデルの知能ではなくシステムの不安定性と捉え、巧妙なプロンプト追加ではなくシステムとして設計するプロンプト・ファーストからシステム・ファーストへの転換を掲げる
- 構成は専門性を担うスキル、常時適用されるガードレール、納品の証跡という層で捉えられ、ルール層はオープンソースのEverything Claude Codeに一部着想を得ている
- 旗艦プロファイルは永続的なコンテキスト、長時間実行、制御された協働、学習した知識を備えた最小の完全なシステムとして、repo-bootstrap、longrun-dev、learn、agent-team-devの4スキルから始めることを推奨する
- Claude CodeとCodexの差異をインストーラが吸収する：スキル配置先は~/.claude/skills/と~/.codex/skills/、常時適用層はClaudeではrules/配下の短いMarkdown、Codexではネイティブなrules/がないため同じガードレールを管理対象ブロックとしてAGENTS.mdへレンダリングする
- 推奨導入はpython3 scripts/install.py --assistant claude/codex --profile flagship --with-python-rulesの一括インストールで、手動コピーも可能だがCodexのガードレールはAGENTS.md管理が必要なためインストーラ利用が望ましいとされる。導入後は手動呼び出しなしにガードレールが常時働く

## リファレンス

- [yuxiaowang-520/harness-craft · Developer tools Agent Skill | MCPMarkets](https://mcpmarkets.com/en/skills/yuxiaowang-520-harness-craft)
- [yuxiaowang-520/harness-craft (GitHub)](https://github.com/yuxiaowang-520/harness-craft)

## 元情報

- https://mcpmarkets.com/en/skills/yuxiaowang-520-harness-craft
