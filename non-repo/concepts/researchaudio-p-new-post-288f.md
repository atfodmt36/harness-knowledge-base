---
title: "1M Lines. Zero Typed by Humans. The Harness Engineering Did the Work."
url: "https://researchaudio.io/p/new-post-288f"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "Lint", "ガードレール", "コードレビュー"]
source: "auto"
source_name: "researchaudio.io"
added_date: "2026-12-06"
space_id: 117
---

# 1M Lines. Zero Typed by Humans. The Harness Engineering Did the Work.

## 概要

OpenAIとAnthropicが独立に公開したハーネスエンジニアリングの報告を比較し、エージェント開発の成否はモデル性能ではなくモデルの外側の仕組みで決まると論じる解説記事。OpenAIの100万行超・約1,500PRの事例と、AnthropicのPlanner／Generator／Evaluator構成の事例を対比する。コンテキストの与え方、品質検証、役割分離といった設計要素の違いと共通点が整理されている。

## 要点

- モデル交換による品質変化は10〜15%程度とされる一方、ハーネスの変更はシステムが動作するか否か自体を左右し、ボトルネックはモデルではなくハーネスにあるというのが両社の共通結論
- OpenAI事例：3人のエンジニアがCodexエージェントで5カ月間に約1,500 PR、100万行超の内部プロダクトを手書きゼロで出荷し、1人1日約3.5 PR・手作業の約10分の1の時間だったとされる
- Anthropic事例：単独エージェントは20分・9ドルで見た目は印象的だが根本的に壊れたレトロゲームメーカーを作ったのに対し、Planner／Generator／Evaluatorの3エージェント構成は6時間・200ドルで動作するアプリを作った
- コンテキスト設計：OpenAIは巨大なAGENTS.mdに全情報を詰め込むとタスクが圧迫され失敗したため、約100行の目次＝マップとしてdocs/へ段階的に開示する方式に変更。Anthropicはコンテキストリセットと引き継ぎを採用
- 品質管理を機械的に強制する：OpenAIはアーキテクチャ境界をカスタムLinterとCIで守り、エラーメッセージ自体に修正指示を埋め込んだ。Anthropicは生成と判断を分離し、EvaluatorエージェントとPlaywrightで検証した
- エンジニアの仕事はコードを書くことから、エージェントが働く環境とフィードバックループを設計することへ移行した

## リファレンス

- [1M Lines. Zero Typed by Humans. The Harness Engineering Did the Work. - ResearchAudio.io](https://researchaudio.io/p/new-post-288f)
- [OpenAI - Harness Engineering (Feb 2026)](https://openai.com/index/harness-engineering/)
- [Anthropic - Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)

## 元情報

- https://researchaudio.io/p/new-post-288f
