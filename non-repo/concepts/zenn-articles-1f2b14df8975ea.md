---
title: "「それもハーネスですか？」AIエージェント時代のHarness Engineeringを整理する"
url: "https://zenn.dev/sho7650/articles/1f2b14df8975ea"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "ガードレール", "ループエンジニアリング", "Lint"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-12-05"
space_id: 108
---

# 「それもハーネスですか？」AIエージェント時代のHarness Engineeringを整理する

## 概要

「何でもハーネス」と呼ばれがちな用法を整理し、Harness Engineeringの射程を明確化した概念解説である。AIモデルの外側にある実行環境とフィードバックループ全体をハーネスと捉え、単なるツール接続やAPI連携との境界を制御ループの有無で説明する。MCP、RAG、ガードレールなどは全体を構成する部品であり、それ自体がハーネスではない点も領域表で示される。営業や顧客との会話で用語の前提をそろえるための判定材料になる。

## 要点

- 定義：Harness Engineeringは確率的に判断するモデル自体を賢くする技術ではなく、制御可能・検証可能・観測可能な仕事の実行者にするため、周囲の実行環境とフィードバックループを設計すること
- Agent = Model + Harnessという整理で、モデルは次に何をすべきかを考え、ハーネスは何を見せるか・何をさせるか・何を禁止するか・結果をどう確認するか・失敗時にどうするか・いつ終了するかを決める
- 本体はツール接続ではなく制御ループであり、接続結果を見て次の行動を決め、やり直しや打ち切りまで面倒を見る段階まで設計して初めてハーネスと言える。ツールをつないだだけではAPI連携に留まる
- MCPはTools接続、RAGはContext/Retrieval、GuardrailsやMemoryも部分要素に過ぎない。全体はInstructions、権限、Orchestration、State/Memory、Verification、Retry/Recovery、人間承認、Observability、Evaluation、Terminationなどを含む
- Prompt EngineeringとContext Engineeringはハーネスに包含される。Martin Fowler掲載の整理では、事前に誘導するGuides（ルール、ドキュメント、system prompt、Skills）と、事後に誤りを知らせるSensors（テスト、lint、ログ、別AIによるレビュー）に分けられる

## リファレンス

- [元記事（Zenn）](https://zenn.dev/sho7650/articles/1f2b14df8975ea)
- [Martin Fowler — Harness Engineering](https://martinfowler.com/articles/harness-engineering.html)

## 元情報

- https://zenn.dev/sho7650/articles/1f2b14df8975ea
