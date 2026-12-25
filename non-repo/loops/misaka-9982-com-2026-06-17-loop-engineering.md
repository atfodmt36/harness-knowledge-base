---
title: "Loop Engineering，给 AI Agent 设计可验证的自我迭代循环"
url: "https://www.misaka-9982.com/2026/06/17/loop-engineering/"
category: "ループ・自律実行"
category_slug: "loops"
frame: "non-repo"
kind: "concept"
tags: ["ループエンジニアリング", "AI駆動開発", "ハーネス", "自己改善ループ", "ガードレール", "ハーネスエンジニアリング"]
source: "auto"
source_name: "www.misaka-9982.com"
added_date: "2026-12-25"
space_id: 240
---

# Loop Engineering，给 AI Agent 设计可验证的自我迭代循环

## 概要

Loop Engineeringを、優れた単発プロンプトを書くことから、Agentが自律的に反復するフィードバックループ自体を設計することへの転換として解説する記事。Agentがタスク発見、コンテキスト構築、実行、観測、検証、修正、停止／人へのエスカレーションをどう行うかを工程として定義する。検証可能なGoal Contract、選択的なContext Builder、自己採点に頼らないVerifier、予算や無進展を含むStop Policy、事後検証のためのTraceが中核とされる。

## 要点

- 単発のプロンプト改善から転換し、システム側がAgentに指示し、ファイル読み取り・コード変更・テスト実行・エラー確認・修正を、検証通過・予算枯渇・人へのエスカレーションまで繰り返す循環を設計するのがLoop Engineeringである
- 位置づけは代替ではなく統合である：Promptが各ラウンドの思考・行動、Contextが見える情報、Harnessがツール・権限・状態・予算を決め、Loopがそれらの反復・検証・停止を決める
- 最小ループは build_context → agent.decide → execute → update_state → verify を予算内かつ未完了の間繰り返す構造で、核となる構成要素にGoal Contract、Context Builder、Action Executor、Verifier、Stop Policyが挙げられる
- Goal Contractは目標・境界・完了基準を検証可能な契約として明示する。曖昧だとAgentが努力しているように見えても完了判定ができない
- Context Builderは毎ラウンドのファイル・ログ・テスト失敗・diff・履歴を全部投入せず選択する。全投入はコスト増とノイズによる注意力の希釈を招く
- Verifierは作業したモデル自身に「完了したか」を問うのではなくテスト・規則・別モデル・人などの外部証拠で検証し、Stop Policyで完了・失敗・予算・進展なしの退出を定め、Traceで変更理由を後から追えるようにする。代表パターンにFix-Test LoopやEvaluator-Optimizer Loop、Triage Loopがある

## リファレンス

- [Loop Engineering，给 AI Agent 设计可验证的自我迭代循环 | Misaka's blog](https://www.misaka-9982.com/2026/06/17/loop-engineering/)

## 元情報

- https://www.misaka-9982.com/2026/06/17/loop-engineering/
