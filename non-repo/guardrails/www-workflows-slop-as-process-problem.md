---
title: "【別枠・概念】AI Slop as a Process Problem — 品質基準をパイプラインゲートとして符号化する（AgentPatterns.ai）"
url: "https://www.agentpatterns.ai/workflows/slop-as-process-problem/"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "AI Slop", "コードレビュー", "CI/CD", "ガードレール", "認知負荷", "DORA"]
source: "user"
source_name: "AgentPatterns.ai"
added_date: "2026-12-03"
space_id: 101
---

# 【別枠・概念】AI Slop as a Process Problem — 品質基準をパイプラインゲートとして符号化する（AgentPatterns.ai）

## 概要

AI Slop（低品質な生成物の出荷）を個人の注意力の問題ではなくプロセスの欠落として捉え直し、CI/CDが壊れたビルドへの対処を自動化へ移したのと同じ転換を、PR単位のゲートで実現する設計パターンを整理した記事（2026年6月公開、11月19日更新）。根拠として2025年DORA報告を引き、AI導入90%増に伴いレビュー時間91%増・PRサイズ154%増・バグ率約9%増という非対称を示す。処方は3層構成で、品質基準をバージョン管理された機械可読ルールにするstandards-as-code、そのルールで全PRを先に審査するper-PRエージェントゲート、そして人間のトリアージ結果からルール自体を磨く改訂ループ。ゲートの増殖やルールの未調整がノイズ化する失敗条件まで明示する、AI Slop対策の設計論。

## 要点

- 問題の捉え直し: Slopが出荷されるのは承認者が不注意だからではなく、パイプラインにマージ前に捕まえる仕組みがないから。人の注意はエージェントの生成量に比例して増やせないため、基準を個人から自動化へ移す
- 実証データ: DORA 2025ではAI導入増とともにレビュー時間+91%・PRサイズ+154%・バグ率+約9%。Cursor導入リポジトリの因果研究では追加行数が初月+281%スパイクし、速度益は3か月で消える一方、静的警告+30%・複雑度+42%が6か月以上残った
- Layer 1 standards-as-code: 基準は1ルール1ファイルのMarkdownでリポジトリに置く。決定的ルール（lint・型・複雑度予算）と判断型ルール（自然言語で書きLLMがdiffに適用）を併用する
- Layer 2 per-PRゲート: 人間が見る前にレビューエージェントが全PRを審査し、自動修正できるものは小さなクリーンアップコミット、判断が要るものはブロック＋コメント。人間の仕事は行単位の検査から指摘のトリアージへ変わる
- Layer 3と失敗条件: 誤検出のトリアージはルール調整の信号、見逃しは新ルールの信号。この改訂ループがないゲートはノイズ化して無視される。ほか、ゲートの増殖、小規模チーム、形式検証が要る規制領域では逆効果になり得る

## リファレンス

- [原典（AgentPatterns.ai）](https://www.agentpatterns.ai/workflows/slop-as-process-problem/)

## 元情報

- https://www.agentpatterns.ai/workflows/slop-as-process-problem/
