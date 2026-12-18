---
title: "NVIDIA/SkillEvaluator — スキルが本当に効くかを3段で測る公式評価フレームワーク"
url: "https://github.com/NVIDIA/SkillEvaluator"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["NVIDIA公式", "SkillEvaluator", "スキル評価", "Skill Lift", "検証・ガードレール", "CI/CD", "Harness Check", "Stars約4,600"]
source: "user"
source_name: "GitHub / NVIDIA 公式"
added_date: "2026-11-27"
space_id: 63
---

# NVIDIA/SkillEvaluator — スキルが本当に効くかを3段で測る公式評価フレームワーク

## 概要

NVIDIA公式の、AIエージェントスキルとプラグインを評価する多段フレームワーク（Stars約4,600、2026-11-27時点、Apache-2.0）。スキルが増えるほど「そのスキルは本当に効くのか、そもそも読み込まれるのか」を誰も測れていないという問題に対し、検証（Tier 1）、意味的な重複検出（Tier 2）、実エージェントでのあり/なし比較（Tier 3）の3段で測る。登録済みのSkillSpector（セキュリティ走査）の姉妹プロジェクトで、NVIDIA Verified Skills の公開パイプラインの一部を担う。スキル自体をテスト対象にする検証・ガードレールの新しい原典。

## 要点

- Tier 1 検証: 500超の静的ルールで品質・スキーマ・版数・PII・ライセンス・Unicode・スクリプトlintを検査し、SkillSpector/Gitleaks/Bandit等でセキュリティとコード完全性も見る。APIキーなしで始められる
- Harness Check が実務的に新しい: バージョン付きプロファイルで各ハーネス（Claude Code、Codex、OpenCode等）がそのスキルを実際に読み込むかを、説明文の文字数上限や探索パスまで含めて判定する
- Tier 2 重複検出: 埋め込みと比較で既存スキルとの重なりや矛盾を検出し、文脈を膨らませる冗長スキルの混入を防ぐ
- Tier 3 実エージェント評価: サンドボックス（Harbor）でスキルあり/なしの同一タスクを実行し、差分を Skill Lift として数値化する。論文に基づく手法で、NVIDIA Verified Skills の公開ゲートに使われる
- CI組み込みが用意されている: skillevaluator ci init でGitHub/GitLab向けの検査ワークフローを作るセットアップPRが開き、変更されたスキルだけをマージ前に止められる

## リファレンス

- [リポジトリ（NVIDIA/SkillEvaluator）](https://github.com/NVIDIA/SkillEvaluator)
- [公式ドキュメント](https://docs.nvidia.com/skills/skillevaluator/agent-skill)
- [関連: NVIDIA/SkillSpector（登録済み）](https://github.com/NVIDIA/SkillSpector)

## 元情報

- https://github.com/NVIDIA/SkillEvaluator
