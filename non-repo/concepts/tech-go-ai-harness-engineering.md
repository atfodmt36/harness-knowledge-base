---
title: "ハーネスエンジニアリングとは？ループとの違いや6要素・導入手順を解説 | テックゴー"
url: "https://tech-go.jp/it-engineer/skill/ai/harness-engineering"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "ループエンジニアリング", "AI駆動開発", "ガードレール", "Hooks"]
source: "auto"
source_name: "tech-go.jp"
added_date: "2026-11-26"
space_id: 53
---

# ハーネスエンジニアリングとは？ループとの違いや6要素・導入手順を解説 | テックゴー

## 概要

CLAUDE.mdに書いた規約が守られない、セッションが変わると設計方針が無視されるといった手戻りを、モデルの賢さではなくモデルの外側の仕組みで解決するハーネスエンジニアリングを解説する記事。言葉が2026年2月頃に広まった経緯、ツール側の内側ハーネスと利用者がリポジトリに置く外側ハーネスの区別、プロンプト／コンテキスト／ループエンジニアリングとの違いを整理する。その上で、ルールファイルやスキル、ツールと権限、メモリなど6要素と、既存の設計・レビュー・CIを少しずつ組み替える導入手順を示す。

## 要点

- ハーネスエンジニアリングはエージェントをモデルとその外側に分け、読ませる情報・触れる範囲・検証方法といったハーネス側を設計してコードの質と安定性を上げる考え方で、モデル性能の向上を待たずに改善できる
- 用語の広がりは単一の提唱者ではなく、2026年2月5日のMitchell Hashimoto氏のブログ（間違いのたびに再発防止の仕組みを作る）や6日後のOpenAIの同名記事が重なったことによるもので、Anthropic等では以前から同様の用法があった
- ハーネスは二層に分ける：ツール開発元が作る内側（実行ループ、ツール呼び出し、会話の圧縮）は選択時にほぼ決まり、利用者が自リポジトリに置く外側（ルールファイル、スキルやフック、テストとCI）が本記事の対象で今日から書き換えられる
- 似た概念との違いは設計範囲の広さにある。プロンプト・コンテキストは対象が限られ、2026年6月にAddy Osmani氏が名付けたループエンジニアリングは、作業の発見・割り振り・検証・次作業の決定という流れ自体を設計する、ハーネスの1つ上の階層と位置づけられる
- 構成する6要素は効き方で分かれる：AGENTS.md・CLAUDE.md等のルールファイルや繰り返し手順を型化したスキルは「読ませて従わせる」もの、MCPを含むツールと権限・ガードレールは「機械で止める」もので、メモリ／コンテキスト設計も要素に含まれる
- 導入は新規手法の全面導入ではなく、既存の設計・レビュー・CI運用の延長として少しずつ組み替える前提で、業務の合間に進める5ステップ、つまずきやすい点、ルールファイルの書き方やISUCON2026等の実例が示される

## リファレンス

- [ハーネスエンジニアリングとは？ループとの違いや6要素・導入手順を解説 | テックゴー](https://tech-go.jp/it-engineer/skill/ai/harness-engineering)
- [Mitchell Hashimoto: My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)
- [OpenAI: ハーネスエンジニアリング：エージェントファーストの世界における Codex の活用](https://openai.com/index/harness-engineering/)
- [LangChain: Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)

## 元情報

- https://tech-go.jp/it-engineer/skill/ai/harness-engineering
