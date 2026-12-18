---
title: "The Harness Is Everything You Can Swap Without Retraining the Model"
url: "https://bogdanbaciu.com/thoughts/the-harness-is-everything-you-can-swap"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "AGENTS.md", "MCP", "ガードレール"]
source: "auto"
source_name: "bogdanbaciu.com"
added_date: "2026-11-30"
space_id: 78
---

# The Harness Is Everything You Can Swap Without Retraining the Model

## 概要

AnthropicとOpenAIが同じ「ハーネス」という語を異なる対象に使っている問題を起点に、モデルの重みを固定したまま交換・変更して結果を変えられるものすべてをエージェントハーネスと定義する記事。モデルが何を見て、何を許され、いつ止まるかを決める要素が境界内であり、ループだけでなくリポジトリの文書やLint、観測環境も含まれる。この置換テストにより、失敗がモデル側かハーネス側かを切り分けやすくなると論じる。

## 要点

- Anthropic（2026年1月）はハーネス／scaffoldを、入力を処理しツール呼び出しを調整して結果を返す、モデルをエージェントとして動かすシステムと定義した
- OpenAIのハーネスエンジニアリング（2026年2月11日）はループではなくリポジトリ側を指す：docs/を記録の正本とし、約100行のAGENTS.mdを百科事典ではなく目次として使い、レイヤー間の依存方向をLintで強制し、worktreeごとのアプリとLogQL／PromQLで照会できる観測スタックを用意する
- 提案される行動的定義：ハーネスとは、モデルが何を見て、何を許され、いつ止まるかを決めるすべてであり、重みを固定したまま変えて結果を動かせる要素である。操作化が置換テスト（重みを一定に保ち1つだけ変えて結果が動くか見る）
- 境界内の構成要素としてコンテキスト、ループ、ポリシー、リトライ、実行、状態、停止条件が挙げられ、OpenAIのリポジトリもAnthropicのループも、同じモデルからの出力を変えた点でハーネスに当たる
- MCPはハーネスではない：仕様の範囲は基本プロトコル、ライフサイクル、認可、サーバ／クライアント機能で、エージェントループ、コンテキスト予算、停止条件を含まず、ポリシーはホスト＝ハーネスに委ねられる
- この境界を引くことで、エージェントの失敗をモデル側か置換可能なハーネス側かに位置づけて切り分けられる

## リファレンス

- [The Harness Is Everything You Can Swap Without Retraining the Model - Bogdan Baciu](https://bogdanbaciu.com/thoughts/the-harness-is-everything-you-can-swap)

## 元情報

- https://bogdanbaciu.com/thoughts/the-harness-is-everything-you-can-swap
