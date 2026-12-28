---
title: "Harness Engineering (Advanced AI Engineering) · Learn & Build AI"
url: "https://learnandbuildai.com/l/advanced/harness-engineering"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "Hooks", "ガードレール", "Lint", "型チェック"]
source: "auto"
source_name: "learnandbuildai.com"
added_date: "2026-12-28"
space_id: 259
---

# Harness Engineering (Advanced AI Engineering) · Learn & Build AI

## 概要

同じモデルでも成果が分かれるのはハーネスの差だとして、モデルを取り巻く仕組み全体を解説するレッスン。エージェントループ、ツール、権限、サンドボックス、コンテキスト管理、メモリ、Hooks、検証、可観測性、リカバリをハーネスの構成要素として整理している。モデル呼び出し前の文脈組み立てから権限チェック、隔離環境での実行、実行後の自動処理までの流れを段階的に示し、成功を検証で証明する考え方を強調する。

## 要点

- ハーネスはモデルをエージェントにする周辺ソフトウェアの総体で、エージェントループと停止条件、ツール層、権限、サンドボックス、コンテキスト管理、メモリ、Hooks、検証、可観測性、リカバリから構成される。モデルがエンジンなら、ハーネスは操舵・ブレーキ・ダッシュボード・シートベルトに当たる
- ツール層はファイル・シェル・検索・API・MCPサーバーを含み、権限システムはツールとパスごとにallow／ask／denyを判定し、実際の操作はコンテナやmicroVMなどのサンドボックス内で実行される
- エージェントループはモデル呼び出しのたびに、システム指示、CLAUDE.md／AGENTS.md等のメモリファイル、計画とToDo、関連ファイルや検索結果、直近のツール結果、ユーザーの要求を組み立て、最大ステップ数・トークン・実行時間などの上限も強制する
- 処理の流れは、モデルのツール呼び出し要求→権限チェック→サンドボックスでの実行→実行後Hooksという順で進む。Hooksは編集後のフォーマットや.envへの書き込み遮断など、決定的な処理を前後に差し込む
- メモリは指示ファイルやノート、コンテキスト管理は各呼び出しへの投入内容・コンパクション・サブエージェントを担い、検証はテスト・型チェック・スクリーンショットで成功を主張ではなく証明する
- 可観測性として全ステップのトレースを残し、リカバリとしてチェックポイント、Gitコミット、リトライを用意することで、実システムで行動するエージェントの失敗からの復旧を可能にする

## リファレンス

- [Harness Engineering (Advanced AI Engineering) · Learn & Build AI](https://learnandbuildai.com/l/advanced/harness-engineering)

## 元情報

- https://learnandbuildai.com/l/advanced/harness-engineering
