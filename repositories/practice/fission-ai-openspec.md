---
title: "Fission-AI/OpenSpec — 変更フォルダ単位の軽量SDD。「硬直より流動的」"
url: "https://github.com/Fission-AI/OpenSpec"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["OpenSpec", "仕様駆動開発", "SDD", "変更管理", "brownfield", "Stores", "Stars約7.6万"]
source: "user"
source_name: "GitHub / Fission AI"
added_date: "2026-11-25"
space_id: 11
---

# Fission-AI/OpenSpec — 変更フォルダ単位の軽量SDD。「硬直より流動的」

## 概要

AIコーディング支援向けの軽量な仕様駆動開発フレームワーク（Stars約7.6万、2026-11-25時点、MIT）。哲学は「硬直でなく流動的、ウォーターフォールでなく反復的、複雑でなく簡単、既存コード前提」。変更ごとにフォルダを作り、proposal（なぜ・何を変える）、specs（要件とシナリオ）、design（技術方針）、tasks（実装チェックリスト）を揃えてから実装し、完了したらアーカイブして仕様側へ反映する。30以上のツールに対応し、チーム向けには仕様を別リポジトリで共有する Stores（ベータ）がある。

## 要点

- 流れ: /openspec-explore（コードを読みながら考える）→ /openspec-propose（変更一式を生成）→ /openspec-apply-change（タスク実装）→ /openspec-archive-change（仕様へ反映）
- 仕様は特殊記法なしの素のMarkdown。要件は SHALL 文＋WHEN/THENシナリオで書き、コードを書く前に人がレビューする
- Spec Kit との対比を自ら明記: あちらは徹底的だが重量級で段階ゲートが硬い。OpenSpec は成果物をいつでも更新でき、段階を固定しない
- テレメトリはコマンド名とバージョンのみで、設定や環境変数で無効化できる

## リファレンス

- [リポジトリ](https://github.com/Fission-AI/OpenSpec)
- [公式ドキュメント](https://openspec.dev/docs)

## 元情報

- https://github.com/Fission-AI/OpenSpec
