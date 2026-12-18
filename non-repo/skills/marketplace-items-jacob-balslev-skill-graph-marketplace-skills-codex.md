---
title: "Codex agent skill"
url: "https://marketplace.agentscli.com/items/jacob-balslev-skill-graph-marketplace-skills-codex"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "AI駆動開発", "Codex", "スキル", "ガードレール", "コードレビュー"]
source: "auto"
source_name: "marketplace.agentscli.com"
added_date: "2026-12-08"
space_id: 127
---

# Codex agent skill

## 概要

agentscliマーケットプレイスに掲載された、Codex利用判断のためのエージェントスキル（SKILL.md）の紹介ページである。CodexをフロンティアGPTを駆動するターミナル中心のハーネスと位置づけ、モデル選択ではなくハーネス選択の観点から、再開可能なセッションやスクリプト可能なexec、権限サンドボックスといった特徴でClaude Codeと区別する。再開・パイピング・レビューなどネイティブ機能への作業の当てはめ方と、避けるべき失敗モードを示すことで、タスクをどのハーネスに任せるかの判断材料を提供している。

## 要点

- 適用範囲の切り分け：Codexハーネスで実行すべきか、ネイティブ機能に収まる作業範囲かの判断に使う。モデル自体のGPT対Claude選択にはgpt-5-5、Claude Codeハーネスの判断にはclaude-code、汎用的な再開可能ループ設計にはautonomous-loop-patternsを使うものとされ、用途が混同されないよう明示されている
- メンタルモデル：Codexは本体（ハーネス）、フロンティアGPTは頭脳という分離で捉える。セッションはトランスクリプト・計画・承認を保持する永続オブジェクトであり、IDで再開できる点が特徴とされる
- ネイティブ機能：再開可能なcodex exec resume、非対話execのstdoutパイピングとインプロセス・ディスパッチ、/permissionsによるサンドボックスモード、MCP、オンデマンドのサブエージェント、/reviewコードレビューエージェント
- 既知の失敗モードとして、自律的でないサブエージェント、Full-Access時のネットワーク到達範囲、コールドなワンショット実行でのコンテキスト喪失を避けることが挙げられている
- 導入と注意：インストールはnpx -y skills add jacob-balslev/skill-graph --skill codex。マーケットプレイス側は、ファイル自体はMITと宣言する一方リポジトリにライセンスファイルがなく、スターも3件のため自前レビュー前提である旨を注意喚起している

## リファレンス

- [Codex agent skill - agentscli marketplace](https://marketplace.agentscli.com/items/jacob-balslev-skill-graph-marketplace-skills-codex)
- [jacob-balslev/skill-graph (GitHub)](https://github.com/jacob-balslev/skill-graph)

## 元情報

- https://marketplace.agentscli.com/items/jacob-balslev-skill-graph-marketplace-skills-codex
