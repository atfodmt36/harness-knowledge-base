---
title: "Gentleman-Programming/gentle-ai — 既存エージェントに記憶・ワークフロー・証拠を持たせる決定論的環境"
url: "https://github.com/Gentleman-Programming/gentle-ai"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["ハーネス", "仕様駆動開発", "テスト駆動開発", "永続メモリ", "コードレビュー", "Claude Code", "Codex", "Stars約1万"]
source: "user"
source_name: "GitHub / Gentleman-Programming"
added_date: "2026-12-17"
space_id: 188
---

# Gentleman-Programming/gentle-ai — 既存エージェントに記憶・ワークフロー・証拠を持たせる決定論的環境

## 概要

Claude Code、Codex、Cursor、Copilot等17種の既存コーディングエージェントを設定するオープンソースの環境構築ツール（Stars約10,017、2026-12-17時点、MIT、Go製）。永続メモリEngramでセッションを跨いで決定を蓄積し、Organic-Driven Development（ODD）で小さな作業は軽く、大きな作業は復元可能な仕様文書で進める。テストファーストを既定とし、Receipt-Driven Development（RDD）ではレビュー対象を凍結してからリスク深さに応じた検証を行うため、レビューが対象の版からずれない。エージェント非依存で、次に取るべき正しい遷移をバイナリ側が決定論的に返す設計が特徴。

## 要点

- Engram（永続メモリ）: エージェントが学んだ決定を書き留め、次セッションでは人に聞く前にメモリを引くため、毎朝の再説明コストを消す
- ODD: 作業を理解度・リスク・再開可能性で大小判定し、小さい変更はサブエージェントなしでインライン実行、大きい作業だけ仕様を逐語で保持する機能文書を持つ
- 委譲は理由があるときだけ: 探索・並行ライター・文脈の受け皿・独立検証者の4理由を名指しできない委譲をしない。ベンチマークで比例ルーティングの効果（小バグで時間・コスト削減等）を計測して公開
- テストファースト既定: 要求ルールごとにREDテストを1つ、触れた既存コマンドには従来挙動のテストを1つだけ置き、盛らない
- RDD（Receipt-Driven Development）: レビュー候補を系譜・リビジョン付きで凍結してからリスク評価し、受動は構造読み戻し、高リスクは4R（Risk/Resilience/Readability/Reliability）で確認。コミットや公開は人の判断に残す

## リファレンス

- [リポジトリ（Gentleman-Programming/gentle-ai）](https://github.com/Gentleman-Programming/gentle-ai)

## 元情報

- https://github.com/Gentleman-Programming/gentle-ai
