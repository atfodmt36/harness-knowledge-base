---
title: "microsoft/playwright — E2Eテスト基盤＋エージェント向け MCP / CLI"
url: "https://github.com/microsoft/playwright"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Playwright", "E2Eテスト", "テスト", "MCP", "Playwright CLI", "Microsoft公式", "検証", "Stars約10.1万"]
source: "user"
source_name: "GitHub / Microsoft 公式"
added_date: "2026-11-25"
space_id: 27
---

# microsoft/playwright — E2Eテスト基盤＋エージェント向け MCP / CLI

## 概要

Microsoft公式のWebテスト・自動化フレームワーク（Stars約10.1万、2026-11-25時点、Apache-2.0）。AI駆動開発の文脈では2つの顔が重要になる。1つは E2E テスト基盤 Playwright Test（自動待機、web-first アサーション、テスト分離、失敗時のトレース記録）。もう1つはエージェントにブラウザを操作させる Playwright MCP と、コーディングエージェント向けにトークン効率を高めた Playwright CLI。Anthropic の長時間実行ハーネスの記事でも、E2E確認の道具としてブラウザ自動化が効いたとされている領域の本命。

## 要点

- Playwright MCP はページをスクリーンショットではなく構造化されたアクセシビリティスナップショットでエージェントに見せるため、視覚モデルなしで決定的に操作できる
- Playwright CLI は MCP よりトークン効率が高いとされ、大きなツールスキーマやアクセシビリティツリーを文脈に載せない設計。スキル付き導入（playwright-cli install --skills）もある
- E2Eテスト側の要点: ロケータは getByRole/getByLabel などユーザーの見え方に寄せる、認証状態は storageState で保存して再利用、失敗時は trace を残して Trace Viewer で全ステップを再生確認
- 自動待機とリトライ付きアサーションにより、固定スリープを書かないテストが標準形になる（エージェントがテストを書くときの型として有効）

## リファレンス

- [リポジトリ](https://github.com/microsoft/playwright)
- [公式ドキュメント](https://playwright.dev)

## 元情報

- https://github.com/microsoft/playwright
