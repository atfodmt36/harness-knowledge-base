---
title: "mdsmithaustin/pstack"
url: "https://github.com/mdsmithaustin/pstack"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["ハーネス", "AI駆動開発", "ループエンジニアリング", "AI Slop", "スキル", "ガードレール"]
source: "auto"
source_name: "github.com"
added_date: "2026-12-21"
space_id: 214
---

# mdsmithaustin/pstack

## 概要

PStackは、エージェントに課題を任せても正しい問題を解き、品質基準を満たし、合意した地点で止まることを目指すコーディングエージェント用スキル集である。PotetoのCursorプラグインを独立したコミュニティが移植し、Claude CodeやCodexなど複数ハーネスで使えるようにした。中心のPoteto Modeが意図の明確化から設計・実装・検証までをプレイブックで統括し、認可された成果物までをループとして管理する。移植版では複数ハーネス対応のAnyharnessやdeslop等の追加スキルも備える。

## 要点

- 対応ハーネスはClaude Code、Codex、Grok Build、fx、Hermes、piの6種で、npx skillsで導入できるCursorプラグインのコミュニティ移植版
- Poteto Modeが意図から認可された到達点までを統括する。到達点は根拠付きの回答、ローカルコミット、レビュー用PRなどから選べ、プロジェクトのルールと権限は引き続き適用される
- 事前に決める範囲はブリーフで明示する。重視点や制約、エージェントに委ねる判断を切り分け、Principlesが随所の判断に嗜好・基準を反映し、Playbooksが設計・実装・検証を通じた最低限の厳密さを担保する
- 移植版のAnyharnessは単一のmodelsファイルと共有アダプタで6ハーネスを扱い、evals/promisesのライブ試行で単発依頼から多段階の実装課題までを検証している
- 追加スキルとして/deslop、/pr-recap、/documentation-impact、/verify-commands、/spec-probes、/runtime-probesを提供する
- 追加プレイブックのAlignmentは未決事項を作業用ブリーフに変換し、Researchは判断のために外部の根拠を集める

## リファレンス

- [mdsmithaustin/pstack](https://github.com/mdsmithaustin/pstack)
- [Poteto's Cursor plugin - pstack（原典）](https://github.com/cursor/plugins/tree/main/pstack)

## 元情報

- https://github.com/mdsmithaustin/pstack
