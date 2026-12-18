---
title: "ハーネスエンジニアリングとは？ ― AIを「指示する」から「環境で導く」へ"
url: "https://www.kcp-8.com/blog/harness-engineering/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "Hooks", "ガードレール"]
source: "auto"
source_name: "www.kcp-8.com"
added_date: "2026-12-14"
space_id: 164
---

# ハーネスエンジニアリングとは？ ― AIを「指示する」から「環境で導く」へ

## 概要

AIエージェントの性能をモデル単体ではなく、モデルを取り巻く環境の設計で決まると捉えるハーネスエンジニアリングを解説する記事である。プロンプトやコンテキストとの違いを整理し、事前に示すガイドと実行後に検知・修正するセンサーによる制御ループを中核に置く。短い規約ファイルやスキル、権限境界、自動検証などの具体要素と、重すぎるハーネスが逆効果になる注意点にも触れる。モデル開発者が担う能力向上と、利用側が担う業務環境の整備という役割分担も示している。

## 要点

- 定義は「モデルを包む外側の制御システム」であり、ツール呼び出し制御、ファイルや記憶の永続化、ライフサイクルフック、サブエージェント管理、終了条件の検証などを含む。Philipp Schmid氏の整理ではモデルがCPU、コンテキストウィンドウがRAM、ハーネスがOS、エージェントがアプリケーションに当たる
- 「Agent = Model + Harness」と捉え、モデルというシェフの能力向上はモデル開発者の仕事、調理場に当たるハーネスを自社業務に合わせて整えるのは利用側の仕事と役割分担する
- プロンプトは一回の指示、コンテキストはウィンドウへの出し入れ、ハーネスはそれらに加えて権限境界・ツール・記憶・自動テスト・承認ゲートまで含むシステム全体の設計と区別される
- 中核は事前制御のガイドと事後検知のセンサーの両輪である。ガイドの例は短いCLAUDE.md／AGENTS.md（1,000ページのマニュアルでなく地図、Claude Codeでは200行以下が目安で詳細は別ファイルへ）、必要時だけ読むスキル、本番DB変更や削除への承認ゲートである
- Mitchell Hashimoto氏が提唱した第5段階「Engineer the Harness」のように、ミスのたびにチャットで指摘して終わらせず、二度と同じミスをしないよう環境へ恒久的な修正を加えることが実践原則になる
- OpenAIが約5カ月、手動コードなしで約100万行・約1,500本のPRを本番出荷したCodex事例などが背景として紹介される一方、2026年後半には重すぎるハーネスが逆に性能を落とすという教訓も出ており、やりすぎを防ぐ設計が求められる

## リファレンス

- [ハーネスエンジニアリングとは？ ― AIを「指示する」から「環境で導く」へ | 株式会社KCP](https://www.kcp-8.com/blog/harness-engineering/)
- [OpenAI: Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)
- [Birgitta Böckeler: Harness engineering for coding agent users (martinfowler.com)](https://martinfowler.com/articles/harness-engineering.html)
- [Mitchell Hashimoto: My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)

## 元情報

- https://www.kcp-8.com/blog/harness-engineering/
