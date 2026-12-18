---
title: "deepseek-ai/deepseek-harness — 「Everything is a Plugin」のDeepSeek公式エージェントハーネス"
url: "https://github.com/deepseek-ai/deepseek-harness"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["DeepSeek", "ハーネス本体", "dsh", "プラグイン", "Cordis", "公式基盤", "Stars約29.2万"]
source: "user"
source_name: "GitHub / DeepSeek AI 公式"
added_date: "2026-12-08"
space_id: 130
---

# deepseek-ai/deepseek-harness — 「Everything is a Plugin」のDeepSeek公式エージェントハーネス

## 概要

DeepSeek AI公式のオープンソース・エージェントハーネス（Stars約29.2万、2026-12-08時点、MIT）。2026年8月13日に公開され、Cordisを基盤とする「Everything is a Plugin」アーキテクチャで、エージェントループ・ツール・UIまでをプラグインとして差し替え可能にした設計が特徴。現在は developer preview で、互換性を壊す変更があり得ると明記されている。npmパッケージ @deepseek-ai/dsh から npx 一発でWeb UIを起動でき、プラグインは GitHub の dsh-plugin トピックで発見できる。Claude CodeやCodexと並ぶハーネス本体の有力な選択肢として押さえるべきリポジトリ。

## 要点

- 設計の中核は「Everything is a Plugin」: Cordis基盤で構成要素を時空間的に組み替え可能にし、フォークではなく差し替えで拡張する
- 起動は npx @deepseek-ai/dsh web のみ。Web UIが既定で http://127.0.0.1:3080 に立つ
- developer preview段階で破壊的変更を明言。SAFETY.mdの安全注意を運用前に確認すべきとREADMEが求めている
- プラグイン生態系: リポジトリに dsh-plugin トピックを付けると発見可能になる仕組みで、コミュニティ拡張が育っている
- 公式ドキュメントは deepseek-harness.github.io/deepseek-harness にあり、READMEは意図的に薄くドキュメント側が正本

## リファレンス

- [リポジトリ](https://github.com/deepseek-ai/deepseek-harness)
- [公式ドキュメント](https://deepseek-harness.github.io/deepseek-harness/)

## 元情報

- https://github.com/deepseek-ai/deepseek-harness
