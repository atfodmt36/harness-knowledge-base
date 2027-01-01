---
title: "JuliusBrussee/caveman — エージェントの発話と読み取りを圧縮してトークンとコストを下げるスキル＋ローカルプロキシ"
url: "https://github.com/JuliusBrussee/caveman"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Agent Skills", "トークン削減", "認知負荷", "Claude Code", "Codex", "ローカルプロキシ", "Stars約13万"]
source: "auto"
source_name: "GitHub / JuliusBrussee"
added_date: "2027-01-01"
space_id: 287
---

# JuliusBrussee/caveman — エージェントの発話と読み取りを圧縮してトークンとコストを下げるスキル＋ローカルプロキシ

## 概要

コーディングエージェントの回答と、エージェントが読み取るツール出力を圧縮してトークン消費とコストを下げるスキル兼ローカルプロキシ（Stars約13万、Forks約7,600、2027-01-01時点、Apache-2.0、Go製）。回答を短くする /caveman 系スキルに加え、ログ・コード・diff・JSON等の読み取り側を質問に必要な行だけに畳む「Read less」、モデルと推論量を課題ごとに選ぶ Auto、エージェントが書いたスクリプトを再利用する Blocks など6つの部品で構成される。READMEは外部検証としてAdobe Researchの論文（caveman式出力でコスト1.4〜2.4倍減）、JetBrainsのA/Bテスト（品質低下なし）、Elasticsearch Labsの再実装（応答トークン63.6%減）を挙げ、自社計測ではClaude Codeセッション全体が42.9%安くなったとする。コード自体は正確なまま保ち、圧縮対象を発話と読み取りに限定する設計が、認知負荷とコストの削減をスキル側で担う実例になっている。

## 要点

- 6部品構成: Say less（回答圧縮）、Read less（ツール出力の圧縮、セッション42.9%安を自社計測）、Auto（モデル・推論量の自動選択）、Blocks（スクリプト再利用）、Waste fixes、Browse（Web圧縮）
- 外部検証が厚い: Adobe Research論文が引用しJetBrainsが86課題のA/Bで品質低下なしを確認。プロンプト側を caveman 化すると回答が悪化するという知見から、利用者の入力には触れない設計
- 導入は `npx @caveman-ai/cli@latest` の1コマンドで、Claude Code、Codex、Gemini CLI、OpenCode等30以上のエージェントに対応し、利用者の既存ログインで動く
- 新製品Caveman Codeは同一モデル比較でTerminal-Bench 4の解決タスク単価がCodex比21%安いと主張する（自社計測、ベンチマーク設定の注記あり）

## リファレンス

- [リポジトリ（JuliusBrussee/caveman）](https://github.com/JuliusBrussee/caveman)
- [公式サイト（caveman.so）](https://caveman.so/code)

## 元情報

- https://github.com/JuliusBrussee/caveman
