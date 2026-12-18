---
title: "【別枠・概念】GitClear調査「Coding on Copilot」— AI普及でコード品質に下向き圧力（AI Slopの実証データ）"
url: "https://www.gitclear.com/coding_on_copilot_data_shows_ais_downward_pressure_on_code_quality"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "AI Slop", "コード品質", "code churn", "GitClear", "重複コード", "保守性"]
source: "user"
source_name: "GitClear（調査レポート）"
added_date: "2026-11-25"
space_id: 36
---

# 【別枠・概念】GitClear調査「Coding on Copilot」— AI普及でコード品質に下向き圧力（AI Slopの実証データ）

## 概要

AI支援がコード品質へ与える影響を大規模データで測った GitClear の調査レポート。約1.5億行（2020–2023年）の変更を分析し、書いてから2週間以内に取り消し・修正される割合（code churn）が AI 以前の水準から倍増する見通しと、コード再利用の低下を報告した。続く2024年版（約2.1億行）では、churn は 3.1%（2020年）→5.7%（2024年）、コピー＆ペースト行は 8.3%→12.3%、リファクタリングにあたる moved 行は約25%→10%未満、重複ブロックは約8倍とされる。いわゆる AI Slop（量は増えるが保守性を蝕む生成物）の議論で最もよく引用される一次データ。

## 要点

- 比喩が的確: AI は「短期雇いの流れの作業者」のように振る舞い、目先のタスク完了には速いが長期の保守性への配慮が薄い、と GitClear は表現する
- 読み方に注意: これは保守性の代理指標の時系列変化で、AI が原因だと証明する対照実験ではない。数値は「自組織の churn や重複の推移を測るべきだ」という警報として使うのが正しい
- 対策側の含意: 重複を増やさず既存コードを再利用させる指示、リファクタリングを別タスクとして明示的に回す運用、churn の観測が、ハーネス側の設計課題になる
- 関連する観測として Faros AI の2025年レポートでは、AI導入率の高いチームで平均PRサイズ+154%、1日あたりPR数+47%、開発者あたりバグ+9% が報告されている（Qiitaの認知負荷記事経由）

## リファレンス

- [原典（GitClear レポート）](https://www.gitclear.com/coding_on_copilot_data_shows_ais_downward_pressure_on_code_quality)

## 元情報

- https://www.gitclear.com/coding_on_copilot_data_shows_ais_downward_pressure_on_code_quality
