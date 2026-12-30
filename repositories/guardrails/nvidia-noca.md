---
title: "NVIDIA/NOCA — コンピュータ操作エージェントの安全な実行・実験のためのNVIDIA公式ツールキット"
url: "https://github.com/NVIDIA/NOCA"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["コンピュータ操作エージェント", "サンドボックス", "セキュリティ", "ガードレール", "評価", "NVIDIA公式", "Stars約1.5万"]
source: "auto"
source_name: "GitHub / NVIDIA"
added_date: "2026-12-30"
space_id: 276
---

# NVIDIA/NOCA — コンピュータ操作エージェントの安全な実行・実験のためのNVIDIA公式ツールキット

## 概要

NVIDIA公式の実験用ツールキットで、デスクトップアプリ・ブラウザ・ターミナルを操作するコンピュータ操作（computer-use）エージェントを、分離された対象マシン上で安全に実行・検査するための基盤（Stars約1.5万、Forks約1,300、2026-12-30時点、Apache-2.0、Python製）。1つのターミナルから複数デスクトップへタスクを実行し、計画用と実行用のモデルを差し替えて比較でき、ツールの承認・記録された操作・結果を検査できる。エージェントの実行環境はNVIDIA OpenShellのサンドボックスが担い、ファイルシステムとネットワークへのアクセスに実行時制御をかける。対象マシンはサンドボックスとは分離され、コントローラは対象ユーザーのセッション経由でのみ作用する。関連論文（arXiv:2612.29645）と、コンピュータ操作エージェントを範囲内に保つ5つの制御を論じたNVIDIA公式ブログが付く。エージェントの暴走を防ぐ分離・承認・記録というガードレール設計の実物である。

## 要点

- 分離実行: エージェントはOpenShellサンドボックス内で動き、対象マシンは別に置かれる。ファイルシステム／ネットワークアクセスには実行時制御がかかる
- 検査可能性: ツール承認、記録された操作列、タスク結果を後から検査でき、複数VM・複数サンドボックスの並行実験を1ターミナルからスクリプト化できる
- 計画モデルと実行モデルを分けて差し替え可能で、モデル組合せによる安全性・成功率の違いを実験設計として比較できる
- NVIDIAのAIセキュリティブログ「5つの制御でコンピュータ操作エージェントを範囲内に保つ」と論文（arXiv:2612.29645）が設計根拠として付属する

## リファレンス

- [リポジトリ（NVIDIA/NOCA）](https://github.com/NVIDIA/NOCA)
- [論文（arXiv:2612.29645）](https://arxiv.org/abs/2612.29645)
- [NVIDIA公式ブログ（AIセキュリティ）](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope)
- [サンドボックス基盤（NVIDIA/OpenShell）](https://github.com/NVIDIA/OpenShell)

## 元情報

- https://github.com/NVIDIA/NOCA
