---
title: "Harness Engineering for AI Code Review -- How OpenAI, Anthropic, and HumanLayer Control Agent-to-Agent Review"
url: "https://dev.to/kenimo49/harness-engineering-for-ai-code-review-how-openai-anthropic-and-humanlayer-control-3f5h"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "コードレビュー", "AI駆動開発", "Lint", "ガードレール", "ループエンジニアリング"]
source: "auto"
source_name: "dev.to"
added_date: "2026-11-28"
space_id: 65
---

# Harness Engineering for AI Code Review -- How OpenAI, Anthropic, and HumanLayer Control Agent-to-Agent Review

## 概要

AIが書いたコードを別のAIにレビューさせるだけでは不十分で、その制御系であるハーネスの設計が品質を左右すると論じる解説記事である。OpenAIのCodexチーム（5か月で100万行超、3人のエンジニアが1人平均3.5件／日のPRをマージ）や6時間超稼働するAnthropicの長時間エージェント、HumanLayerの整理を横断し、コンテキスト設計、レビューループ、リンターによるフィードバックを比較する。OpenAIのプログレッシブ・ディスクロージャーやAnthropicの1機能ずつの増分実装など、機械的確認はエージェント間で回し、人間は例外時にのみ介入する運用像を示す。

## 要点

- ハーネスエンジニアリングの定義：Mitchell Hashimotoは「エージェントがミスをしたら、同じミスを繰り返さないよう環境を改善すること」とし、HumanLayerはこれをコンテキストエンジニアリングの一部、すなわちエージェントのコンテキストウィンドウを管理する設定の設計と位置づける
- OpenAIのAGENTS.md運用：規約・設計・文脈を詰め込んだ巨大ファイルは失敗し、約100行の目次に絞り、必要な文書だけを都度参照させるプログレッシブ・ディスクロージャーに転換した
- OpenAIのエージェント間レビューループ：Codexが変更を生成し自己レビューした後、ローカルとクラウドの追加エージェントレビューを受け、指摘に対応して全レビュアーが通過するまでループする。人間は新規アーキテクチャ判断、セキュリティに敏感な変更、プロダクト方向性の3ケースでのみ介入する
- OpenAIの教育的リンター設計：カスタムリンターに違反の「なぜ」を埋め込み、単なる機械的指摘ではなくエージェントへのフィードバックとして機能させる
- Anthropicの2フェーズ方式：Initializer Agentがinit.sh、claude-progress.txt、200件超の機能リストをJSON（全てpasses: false）で作り初期コミットし、以降のCoding Agentは進捗とGit履歴を読み、正確に1機能だけ実装してテスト通過後にpasses: trueへ更新しクリーンにコミットして次セッションへ引き継ぐ
- HumanLayerはハーネス構成要素を6つのレバーに整理し、サブエージェントをコンテキストのファイアウォールとして使う考え方を示す

## リファレンス

- [Harness Engineering for AI Code Review -- How OpenAI, Anthropic, and HumanLayer Control Agent-to-Agent Review (DEV Community)](https://dev.to/kenimo49/harness-engineering-for-ai-code-review-how-openai-anthropic-and-humanlayer-control-3f5h)

## 元情報

- https://dev.to/kenimo49/harness-engineering-for-ai-code-review-how-openai-anthropic-and-humanlayer-control-3f5h
