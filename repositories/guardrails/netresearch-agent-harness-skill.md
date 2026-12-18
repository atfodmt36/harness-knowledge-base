---
title: "netresearch/agent-harness-skill — リポジトリをagent-readyにする検証優先のハーネス導入スキル"
url: "https://github.com/netresearch/agent-harness-skill"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["ハーネス", "検証", "ガードレール", "CI/CD", "GitHub Actions", "gitフック", "AGENTS.md", "成熟度モデル"]
source: "user"
source_name: "GitHub / Netresearch DTT GmbH"
added_date: "2026-11-29"
space_id: 75
---

# netresearch/agent-harness-skill — リポジトリをagent-readyにする検証優先のハーネス導入スキル

## 概要

リポジトリにエージェント用ハーネス基盤を導入・検証・強制するためのAgent Skill（2026-11-29時点、コミット332件・リリース17件、コードはMIT／コンテンツはCC-BY-SA-4.0）。考え方の核心は、個人のスキル導入に頼らず、CIワークフロー、gitフック、規約としてリポジトリ自体に強制機構を埋め込むこと。これによりスキルを持たない人間やAIの貢献者にも同じガードが効く。スキル自体はインストーラであり、導入後はハーネスが自分自身を維持する、という役割分担が明快。検証スクリプトはスキルなしでも単体で動き、GitHub Actions形式の出力にも対応する。

## 要点

- verify-first（検証優先）が原則: まずハーネスの一貫性を検査し、不足する成果物を作るのはその次。専門作業は既存スキルへ委譲し、自分は検証に徹する
- 成熟度は3段階: Level 1 Basic（AGENTS.mdが索引形式で存在しコマンドが文書化されている）、Level 2 Verified（参照がすべて解決し、文書化コマンドと実体が一致し、CIでハーネス検証が動く）、Level 3 Enforced（検証が必須チェック化され、gitフックがclone時に自動有効化され、ドリフト検出が動く）
- 強制は3層: Hard（CIとブランチ保護、サーバ側で止める）、Automatic（.envrcやgitフック、導入時に自動で効く）、Soft（AGENTS.mdやPRテンプレート等の規約）。どの層の機構がスキルなしでも効くかが表で明示されている
- AGENTS.mdは百科事典ではなく150行未満のコンパクトな索引として扱い、肥大化を検証で防ぐ
- 設計判断がADRとして5件残されている（検証優先、強制レイヤー、スキル委譲、AGENTS.md索引化、チェックポイント型成熟度）。自リポジトリ自体にもセキュリティ検査やハーネス検証のCIが常時かかっている

## リファレンス

- [リポジトリ](https://github.com/netresearch/agent-harness-skill)

## 元情報

- https://github.com/netresearch/agent-harness-skill
