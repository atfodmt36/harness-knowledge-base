---
title: "Codexで使っているAGENTS.mdと6つのスキル"
url: "https://zenn.dev/tamitami/articles/codex-agents-and-skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "AI駆動開発", "Codex", "AGENTS.md", "スキル"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-11-27"
space_id: 60
---

# Codexで使っているAGENTS.mdと6つのスキル

## 概要

Codexの日常運用として、グローバルなAGENTS.mdには最小限の常時指示だけを置き、個別の作業手順は用途別のスキルに委ねる構成を紹介する実践記事。スキルはskills.shで探してCLIで導入し、使用前の告知を義務づけることでエージェントによる自動選択も把握できるようにしている。企画を詰める、文章を整える、UIを確認・作成するといった6スキルの使い分けと、grill-me利用時の依存上の注意が具体的に示される。

## 要点

- AGENTS.mdの分担：ユーザー共通の指示は ~/.codex/AGENTS.md に、案件ごとのルールはプロジェクト内のAGENTS.mdに置き、共通と個別を分ける
- AGENTS.mdに常時書くのは2点だけに絞る：常に日本語で回答すること、スキル使用時は明示指定・自動選択を問わず作業開始前にスキル名と目的を日本語で一言知らせること。これにより自動選択の可視化も図る
- 詳細な手順はAGENTS.mdに詰め込まずスキル側に委譲する：文章の直し方やUIの確認項目は各スキルが担い、規約ファイルは最小限に保つ
- スキルの探索・導入はVercel公開のディレクトリ skills.sh と skills CLIを使う。例として npx skills add vercel-labs/agent-skills でインストールする
- 6スキルの使い分け：grill-me＝企画・設計の曖昧さを質問で詰める、natural-japanese＝AI生成文を自然な日本語に整える、yomiyasu＝自筆文を読みやすく直す、web-design-guidelines＝UIをガイドラインで確認、vercel-react-best-practices＝React/Next.jsを主に性能面で確認、frontend-design＝画一的なAI風の見た目を避けてUIを作る
- 注意点：最新のgrill-meは単独インストールでは動かない可能性があり、grillingスキルも併せてインストールする必要がある

## リファレンス

- [Codexで使っているAGENTS.mdと6つのスキル（原典）](https://zenn.dev/tamitami/articles/codex-agents-and-skills)
- [skills.sh](https://skills.sh/)
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)
- [AGENTS.md 公式サイト](https://agents.md/)

## 元情報

- https://zenn.dev/tamitami/articles/codex-agents-and-skills
