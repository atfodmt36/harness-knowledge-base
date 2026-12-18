---
title: "AGENTS.md・CLAUDE.md・SKILL.md は何が違う？ 毎回読む指示と、使うときだけ読む手順"
url: "https://zenn.dev/masafumi_ai/articles/00021-agents-claude-skill-md-diff"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "AGENTS.md", "CLAUDE.md", "SKILL.md"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-12"
space_id: 153
---

# AGENTS.md・CLAUDE.md・SKILL.md は何が違う？ 毎回読む指示と、使うときだけ読む手順

## 概要

Claude Code・Codexなどで混同しやすいAGENTS.md、CLAUDE.md、SKILL.mdを、読まれるタイミングで区別する解説記事。AGENTS.mdとCLAUDE.mdはセッション開始時に毎回読まれる常時の決まり、SKILL.mdは名前と説明だけが常時一覧化され本文は必要時にだけ読まれる作業別手順書と整理する。段階的開示のトークン目安、ツールごとの置き場所、使い分けの診断表やdescriptionの書き方まで、公式ドキュメントに基づいて示している。

## 要点

- AGENTS.mdとCLAUDE.mdは毎回読まれる常時指示、SKILL.mdは使うときだけ本文が読まれる作業別手順書という、読まれるタイミングの違いで区別する。AGENTS.mdはCodexが作業開始前に毎回読み、Claude CodeではCLAUDE.mdがないときに代替として読む
- 書く内容の目安：AGENTS.md／CLAUDE.mdにはビルド・テストコマンド、コード規約、触らないファイル、プロジェクト構成など全作業で守る決まりを、SKILL.mdにはリリース作業など特定作業の手順やチェックリストを書く
- スキルは段階的開示で読まれる。起動時はnameとdescriptionのメタデータ約100トークンだけ、利用が決まると本文（5,000トークン未満推奨）、scripts/・references/・assets/は必要時だけ読まれる。Codexでは初期の一覧はコンテキストウィンドウの最大2%に制限される
- 置き場所はツールで異なる。Claude Codeはプロジェクトの.claude/skills/<スキル名>/SKILL.mdと~/.claude/skills/、Codexは作業フォルダからリポジトリルートまでの各.agents/skillsと$HOME/.agents/skills
- 暗黙にスキルが選ばれるかはdescription次第であり、短くし、使う場面ときっかけになる言葉を前半に書く。CLAUDE.md内で長くなった手順部分はスキルへ移すのが公式の案内とされる
- 落とし穴：作業フォルダやその上位にCLAUDE.mdがあると、Claude Codeが既定でAGENTS.mdを読まない場合がある

## リファレンス

- [AGENTS.md・CLAUDE.md・SKILL.md は何が違う？ 毎回読む指示と、使うときだけ読む手順（Zenn）](https://zenn.dev/masafumi_ai/articles/00021-agents-claude-skill-md-diff)
- [Agent Skills - Specification](https://agentskills.io/specification)
- [AGENTS.md 公式サイト](https://agents.md/)
- [Claude Code - Extend Claude with skills](https://code.claude.com/docs/en/skills)
- [OpenAI Codex - Build skills](https://developers.openai.com/codex/skills)

## 元情報

- https://zenn.dev/masafumi_ai/articles/00021-agents-claude-skill-md-diff
