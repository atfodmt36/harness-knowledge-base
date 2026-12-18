---
title: "plugins/pstack/README.md at d4d1e656b0668d67ea5d42efcd8e61e042f24079"
url: "https://git.tla.so/erickim/plugins/src/commit/d4d1e656b0668d67ea5d42efcd8e61e042f24079/pstack/README.md"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "practice"
tags: ["ハーネス", "AI駆動開発", "検証", "並列エージェント", "Cursor", "Claude Code"]
source: "auto"
source_name: "git.tla.so"
added_date: "2026-12-09"
space_id: 135
---

# plugins/pstack/README.md at d4d1e656b0668d67ea5d42efcd8e61e042f24079

## 概要

Cursor勤務の著者が日常業務で使うエージェント用スキル群pstackのREADME。単一の入口スキル/poteto-modeが依頼に応じて23種のプレイブックと他のスキルを組み合わせ、再現・修正・検証まで厳密に進める設計になっている。セットアップでは推論予算とモデルを選ぶだけでなく、利用中のハーネスが実行できるサブエージェントや外部ランナーを検出し、モデルカタログを前提にしない。検証可能なコードへの信頼を前提に複数エージェントを並列化し、少ないコード量で品質を上げることを目指す。

## 要点

- 著者poteto（Meta、Netflix、Cursor勤務、React Core TeamでReact Compilerに関与）が日常的に使うスキル群をpstackとして公開。行数を最大化するのではなく、より少ないが検証可能な高品質コードを目指す
- 入口は/poteto-mode：依頼内容を読み、23種のプレイブックから適切なものを選び、必要に応じて他の状況別スキルを呼び出す。再現→修正→検証や、就寝中のスタックのマージ完了といった使い方を例示
- /setup-pstackで推論予算と利用モデルを選ぶ際にハーネスの境界を検出する。ネイティブなサブエージェントが使える場合はそれを使い、使えない場合は確認済みの外部ランナーによる読み取り専用の異系統モデルレビューに切り替える
- デフォルトのモデル分担は、機能実装・リファクタリング・バグ修正・性能改善・hillclimb等のコード委譲をGrok、最も難しい変更・文章・判断をOpus 5.5に割り当てる構成で、setupで変更可能
- 1体のエージェントに深く任せても厳密なエンジニアリング原則と検証が担保される前提で、複数エージェントをpoteto-modeで並列起動する「fearless parallelism」を掲げる
- Cursorでは/add-plugin pstack、Claude Codeでは/plugin marketplace add cursor/pluginsと/plugin install pstack@cursor-pluginsで導入。Claude Codeでは/pstack:poteto-modeのように接頭辞が付く等の差異はハーネスリファレンスに整理されている

## リファレンス

- [pstack README（erickim/plugins、Forgejo）](https://git.tla.so/erickim/plugins/src/commit/d4d1e656b0668d67ea5d42efcd8e61e042f24079/pstack/README.md)

## 元情報

- https://git.tla.so/erickim/plugins/src/commit/d4d1e656b0668d67ea5d42efcd8e61e042f24079/pstack/README.md
