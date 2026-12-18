---
title: "【別枠・概念】Harness engineering（OpenAI）— 人間がコードを書かない開発で学んだこと"
url: "https://openai.com/index/harness-engineering/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "概念", "Harness Engineering", "OpenAI", "Codex", "AGENTS.md", "agent legibility"]
source: "user"
source_name: "OpenAI 公式ブログ"
added_date: "2026-11-25"
space_id: 23
---

# 【別枠・概念】Harness engineering（OpenAI）— 人間がコードを書かない開発で学んだこと

## 概要

OpenAIのチームが約5か月、手書きコード0行で製品（約100万行、PR約1,500件、エンジニア3〜7人）を Codex だけで作った実験の記録。「人間は操縦し、エージェントが実行する」が原則で、エンジニアの仕事は環境の設計、意図の明示、フィードバックループの構築に変わる。失敗したときの修正は「もっと頑張らせる」ことではなく「何の能力が欠けていて、それをエージェントに読み取れて強制できる形にするか」を問うことだった、というのが全体を貫く考え方。リポジトリではなく概念記事のため別枠に収録。

## 要点

- 巨大な AGENTS.md 1枚は失敗した（文脈を圧迫する、全部重要だと何も重要でなくなる、即座に腐る、検証できない）。解法は AGENTS.md を約100行の目次にし、知識の正本は構造化した docs/ に置く漸進的開示
- 知識はリポジトリの中にバージョン管理された形でないとエージェントには存在しない（agent legibility）。Slackや人の頭の中の知識は読めない
- アーキテクチャは不変条件で縛る: 層と依存方向を固定し、カスタムリンタと構造テストで機械的に強制。リンタのエラーメッセージ自体に修正指示を埋め込む
- アプリUI・ログ・メトリクスをエージェントが直接読めるようにし（worktreeごとに起動、LogQL/PromQLで問い合わせ可能）、人のQA容量がボトルネックになる問題に対処
- スループットが上がると合流哲学も変わる: 阻害ゲートは最小化し、PRは短命に。修正が安く、待つことが高い世界での合理性

## リファレンス

- [原典（OpenAI）](https://openai.com/index/harness-engineering/)
- [関連リポジトリ: openai/codex](https://github.com/openai/codex)

## 元情報

- https://openai.com/index/harness-engineering/
