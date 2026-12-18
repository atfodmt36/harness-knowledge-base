---
title: "PromptPartner/agentsmith — 「完了の前に証明を」検証レシート型ハーネス"
url: "https://github.com/PromptPartner/agentsmith"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["agentsmith", "検証", "ガードレール", "maker/checker", "AGENTS.md", "自己改善ループ", "Stars約146"]
source: "user"
source_name: "GitHub / PromptPartner"
added_date: "2026-12-12"
space_id: 155
---

# PromptPartner/agentsmith — 「完了の前に証明を」検証レシート型ハーネス

## 概要

「Proof before done（完了の前に証明を）」を掲げるオープンソースのエージェントハーネス（Stars約146、2026-12-12時点、MIT、2026年12月時点の設計）。コードに限らずデータ・文書・調査・デザイン・運用・セキュリティまで、仕事の種類ごとの work profile が「完了」の定義を決める。フロンティアモデル向けの既定は lean ルール（約100行：前提、止まって聞く条件、秘密情報、破壊的Git操作、完了の定義のみ）で、プロセス規則はプロジェクト自身のチェックが強制する。小さいモデル向けには full な guided tier を用意し、両者を同じ課題で実測比較した結果（lean は品質でほぼ互角、コストは Claude で19%・Codex で7%減）も公開している。agentsmith verify が .harness/verify.conf のチェックを実行して結果ごとにレシート（receipt）を残し、無人実行では maker と別の checker が「完了宣言」と「完了」の間に入る。

## 要点

- 検証が中心: agentsmith verify がプロジェクトのチェックを実行し結果のレシートを記録する。任意の pre-commit フックは秘密情報らしいコミットを止める
- lean ルールは約100行に絞り、現行フロンティアモデルが既に守るプロセス規則を外した。guided tier との実測比較と未検証項目（not shown）まで結果を公開する姿勢が特徴
- work profile（software-dev、devops-setup、document-creation、data-crunching、deep-research、security-audit 等）が種類ごとに「完了の証拠」を定義する
- 無人実行は bounded: サンドボックス、ネットワークなし、予算と試行回数の上限、別コンテキストの checker、マージは人が行う
- 導入物は AGENTS.md を正本とし、Claude Code 向けにそれを取り込む CLAUDE.md を生成する二重管理回避の設計。.harness/verify.conf と .agentsmith/state.json で所有範囲を分ける

## リファレンス

- [リポジトリ（PromptPartner/agentsmith）](https://github.com/PromptPartner/agentsmith)
- [公式サイト agentsmith.diy](https://agentsmith.diy)

## 元情報

- https://github.com/PromptPartner/agentsmith
