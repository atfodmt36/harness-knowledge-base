---
title: "Loop Engineering：讓 Agent 持續自我改善的四層迴圈設計"
url: "https://hackmd.io/@slking995/ry00vHgBMx"
category: "ループ・自律実行"
category_slug: "loops"
frame: "non-repo"
kind: "concept"
tags: ["ループエンジニアリング", "自己改善ループ", "ハーネス", "ハーネスエンジニアリング", "AI駆動開発"]
source: "auto"
source_name: "hackmd.io"
added_date: "2026-12-29"
space_id: 264
---

# Loop Engineering：讓 Agent 持續自我改善的四層迴圈設計

## 概要

LangChainのSydney RunkleによるLoop Engineeringウェビナーをまとめたノートで、Agentを信頼でき、観測・テスト可能で、継続的に改善されるものにするための四層ループを解説する。同じモデルでもハーネス次第で価値が大きく変わるという前提のもと、内側からモデル・ツール循環、検証、イベント駆動、自己改善へと積み上げる。最外層ではtraceから失敗パターンを抽出してハーネス自体を自動更新し、その変更をevalで検証することが重視される。

## 要点

- ハーネスの前提：同じモデルでも周囲のハーネス次第で価値が大きく変わる。モデルの知能が固定である以上、特定用途で有用にするのはハーネスであり、その中核がループ設計で、build・test・deploy・monitorというAgent開発ライフサイクルを貫く
- Level 1 核心Agentループ：モデルが文脈を受け取り、ツールを呼び、観測結果を得て継続可否を判断する基本循環。この層の設計は適切なモデル選択と適切なツール付与に帰着する
- Level 2 検証ループ：graderがrubricに基づき成果を判定し、未達ならAgentに差し戻して再実行させ、通過時のみ完了とする。自動チェックで代行を信頼可能にする層
- Level 3 イベント駆動ループ：SlackやGitHubなど日常の協働システムに組み込み、イベントで起動されることで初めてAgentが実務で使われる。独立したWebツールとして置かないことが要点
- Level 4 自己改善ループ：背景のengine Agentがtraceをバッチ分析し、ツールの引数誤り、文脈不足による呼び出し漏れ、文書作成の好みの不遵守などの反復する失敗パターンを検出し、prompt・ツール説明・skills・memoryを更新してソースへ戻す
- 改善対象はtool description・prompt・skills等の手続き的なものと、実行を跨いで保持する利用者嗜好などの意味的memory（memory consolidation）に分かれる。変更を安心して取り込むには、regressionがないか検証するevalスイートが必須条件になる

## リファレンス

- [Loop Engineering：讓 Agent 持續自我改善的四層迴圈設計 - HackMD](https://hackmd.io/@slking995/ry00vHgBMx)
- [LangChain Deep Agents - GitHub（Level 1・2の実演として言及）](https://github.com/langchain-ai/deepagents)
- [LangSmith - LangChain公式](https://www.langchain.com/langsmith)

## 元情報

- https://hackmd.io/@slking995/ry00vHgBMx
