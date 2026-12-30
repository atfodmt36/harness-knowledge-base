---
title: "google/skills — Google製品・Google Cloud向けAgent SkillsのGoogle公式リポジトリ"
url: "https://github.com/google/skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Agent Skills", "Google Cloud", "公式", "SKILL.md", "GCP", "Stars約2.8万"]
source: "auto"
source_name: "GitHub / Google"
added_date: "2026-12-30"
space_id: 277
---

# google/skills — Google製品・Google Cloud向けAgent SkillsのGoogle公式リポジトリ

## 概要

Google公式のAgent Skills集で、Google製品・技術、とりわけGoogle Cloud向けのスキルを収録する（Stars約2.8万、Forks約2,300、2026-12-30時点、Apache-2.0）。`npx skills add google/skills` で導入でき、スキル単位の選択、対象エージェントの設定、プロジェクト／グローバルの導入範囲を選べる。収録スキルは、IAM認証・認可や基盤構築といったCloudのレシピ系、ソリューションアーキテクチャのワークフロー、マルチエージェントセキュリティ、Google Cloud上でのAIエージェント構築・デプロイ、GKE推論への移行ガイドなど多岐にわたる。プラットフォーム公式が自社製品向けスキルを配布する形態の代表例で、android/skills（登録済み）と並ぶGoogleのスキル供給ラインである。

## 要点

- 導入は `npx skills add google/skills`、更新は `npx skills update`（廃止スキルの削除選択肢つき）。スキル単位・対象エージェント・導入範囲を選べる
- Cloudレシピ系（IAM認証、基盤構築、オンボーディング）から、ソリューションアーキテクチャ、マルチエージェントセキュリティ、エージェント構築・デプロイまでをカバー
- スキル探索用の「Google Skill Finder」スキル自体も収録され、カタログ内検索をエージェント側から行える
- Agent Skills のオープンフォーマット（agentskills.io）に準拠し、特定ベンダーのエージェントに縛られない配布形態を取る

## リファレンス

- [リポジトリ（google/skills）](https://github.com/google/skills)
- [skills.sh の google/skills ページ](https://skills.sh/google/skills)
- [Agent Skills 公式サイト](https://agentskills.io/home)

## 元情報

- https://github.com/google/skills
