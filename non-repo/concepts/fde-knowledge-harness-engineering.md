---
title: "ハーネスエンジニアリングとは？AIエージェントを安全に動かす設計｜BizCodeX-FDE"
url: "https://fde.bizcodex.jp/knowledge/harness-engineering/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "ガードレール", "Lint", "型チェック"]
source: "auto"
source_name: "fde.bizcodex.jp"
added_date: "2026-11-29"
space_id: 71
---

# ハーネスエンジニアリングとは？AIエージェントを安全に動かす設計｜BizCodeX-FDE

## 概要

AIエージェントの誤りを指示文の工夫だけで減らそうとせず、モデルの周囲に止める・見つける・直させる仕組みを作り足していくハーネスエンジニアリングの概念解説。Agent＝Model＋Harnessという定義、2026年初頭からの系譜、製品側の内側と利用者側の外側の区別を整理する。そのうえでハーネスをガイド・強制・センサー・人の4層で捉え、誤りの性質に応じてどの層に足すかを判断する考え方を示す。

## 要点

- 定義：Agent＝Model＋Harnessと捉え、ハーネスはループ、ツール実行、渡す情報の選別、結果検証などモデル以外のすべて。ハーネスエンジニアリングは誤りが起きるたびに同じ誤りが再発しない仕組みをモデルの周囲に作り足す仕事
- 系譜：2026年2月にMitchell Hashimotoが「Engineer the Harness」、OpenAIがCodexの事例で、2026年4月にBirgitta Böckelerがmartinfowler.comでガイド（事前）とセンサー（事後）への整理を提示した
- 内側と外側の区別：システムプロンプトや標準ツールなど製品側が作り込む内側に対し、利用者が足せる外側が指示ファイル、スキル、権限設定、リンタ、テスト、CIであり、実務の主戦場になる
- 4層モデル：進め方と合格基準を伝えるガイド、実行前に触れる範囲を止める強制、作業後に型検査・Lint・テスト・構造テスト・評価セット・CIで誤りを見つけるセンサー、差分を判定し停止を判断する人
- センサーの設計：エージェント自身が実行し結果を読んで直せる形にするとループが途切れず最もよく働く。ガイド／センサーはさらに計算的（雛形・型定義・Lint等、決定的で速い）と推論的（指示ファイル・スキル・LLMレビュー等、遅く揺れる）に分けられる
- 誤りへの対応順序：誤りの性質から足すべき層を決め、指示ファイルへの書き足しは最後の手段とする。伝えるべきはガイド、止めたいものは強制、見つけたいものはセンサーに置く

## リファレンス

- [ハーネスエンジニアリングとは？AIエージェントを安全に動かす設計｜BizCodeX-FDE](https://fde.bizcodex.jp/knowledge/harness-engineering/)
- [OpenAI: Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)
- [Mitchell Hashimoto: My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)
- [Birgitta Böckeler: Harness engineering for coding agent users (martinfowler.com)](https://martinfowler.com/articles/harness-engineering.html)

## 元情報

- https://fde.bizcodex.jp/knowledge/harness-engineering/
