---
title: "AGENTS.md vs. skills: コーディングエージェントを導く方法"
url: "https://circleci.com/ja/blog/agents-md-vs-skills/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "AGENTS.md", "Skills", "コンテキスト設計"]
source: "auto"
source_name: "circleci.com"
added_date: "2026-12-15"
space_id: 173
---

# AGENTS.md vs. skills: コーディングエージェントを導く方法

## 概要

コーディングエージェントへの指示の置き場所として、常時読み込まれるAGENTS.mdと、必要時にだけ読み込まれるSkillsを比較した解説記事。違いは形式ではなく、適用範囲と読み込みタイミングにあるとし、小さく安定した共通事項は前者、大規模で状況依存の手順は後者に分け、両者を併用するのが現実的だと整理する。さらに、どちらが効くかを感覚で決めず、固定したタスクと検証可能なチェックによる再現可能なevalループで設定変更を測る方法を提示している。

## 要点

- AGENTS.mdはリポジトリルートのMarkdownでセッション開始時に常時読み込まれる。ビルド・テストコマンド、リポジトリ構成、コーディング規約など、小さく安定しほぼ全タスクに当てはまる事実を置くのに向く
- SkillsはAnthropicがClaude向けに導入したモジュール式バンドルで、指示に加えスクリプトや参考資料を含められる。最初は名前と説明だけが示され、タスクに合致した時だけ完全な指示をオンデマンドで読み込む
- 使い分けの軸は範囲と読み込みタイミングであり、常時必要な基盤はAGENTS.md、大規模・状況依存・手順的な内容（リリースチェックリスト、マイグレーション、特定ファイル向けレビュー基準等）はSkillsに分け、多くのチームは両方を併用する
- 記事が引くVercelの直接比較evalでは、常時読み込まれるAGENTS.mdがタスクセットで100%のパス率に達した一方、Skills版は79%が上限だったとされる。オンデマンド読み込みは発動しないリスクを伴う
- 再現可能なevalループは4要素で作る: 開始状態を固定したFixtures、テスト実行や配置先など観察可能な検証対象、変更ファイル・実行コマンド・diffを記録するrunner、grep・ファイル存在・Lint等で合否を返すchecker
- 設定変更の効果は印象ではなく同じ入力での反復測定で判断すべきであり、AGENTS.mdかSkillsかという選択自体はエージェント指導の中では相対的に重要度が低いと結論づけている

## リファレンス

- [AGENTS.md vs. skills: コーディングエージェントを導く方法 - CircleCI](https://circleci.com/ja/blog/agents-md-vs-skills/)
- [AGENTS.md 公式サイト](https://agents.md/)
- [OpenAI Codex - AGENTS.md ガイド](https://developers.openai.com/codex/guides/agents-md)
- [Anthropic - Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

## 元情報

- https://circleci.com/ja/blog/agents-md-vs-skills/
