---
title: "【実践事例・公開リポジトリなし】チームへのハーネス導入 — 置き方3方式を実測比較しHome Repo方式を選んだ記録（Qiita / 0ta2、スタンバイ）"
url: "https://qiita.com/0ta2/items/c8c63e43ec752d31cdd3"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "ハーネス導入", "マルチリポジトリ", "Home Repo", "Hooks", "Claude Code", "Devin"]
source: "user"
source_name: "Qiita / 0ta2（スタンバイ）"
added_date: "2026-12-09"
space_id: 138
---

# 【実践事例・公開リポジトリなし】チームへのハーネス導入 — 置き方3方式を実測比較しHome Repo方式を選んだ記録（Qiita / 0ta2、スタンバイ）

## 概要

10個超のリポジトリを持つチーム（スタンバイ）が、Claude Codeハーネスを複数リポジトリで共有する置き方を検討・導入した実践記録（2026-11-27公開、12-03更新、Advent Calendar記事）。Home Repo方式・Plugin方式・Workspace親リポジトリ方式の3案を、Claude Code 2.1.332で最小構成を作って実測比較し、CLAUDE.md・rules・Skill・hookの全てを1か所で共有できるHome Repo方式を採用した。導入後は最小構成からPRで育てる運用にし、11月末時点でSkill 27個・参照ドキュメント23件・PR 100件超まで成長。古くなった記述の突き合わせ修正はDevinに任せ、消すかどうかの判断は人間が持つ分担も示す。

## 要点

- 読み込み範囲の実測: CLAUDE.mdとrulesはgitルートを越えて上位へたどる／Skillはgitルートまで／hookは起動ディレクトリのみ。マーカー文字列とinitイベントで3回ずつ検証した結果
- Home Repo方式の決め手はhookの確実な配布: 規約外ブランチ名や自動生成コード・デプロイ設定の手編集をhookで止める運用上、Pluginでは配れないrules・CLAUDE.mdも含め全部を共有できる方式が要った
- パスは個人差があるのでgitignoreしたCLAUDE.local.mdに分離し、見本（.sample）との差分は起動時hookで警告する
- 育て方はPR駆動: 実作業で気づく→PRで足す→定例で共有・判断。レビュー観点は「チームの共通知識として妥当か」
- 保守の分担: 記述と実物のズレ修正PRはDevinが自動作成し人間がレビュー。rulesの削除・統合は「消すには根拠が必要、残すのに根拠はいらない」を基準に人間が判断する

## リファレンス

- [原典（Qiita記事）](https://qiita.com/0ta2/items/c8c63e43ec752d31cdd3)

## 元情報

- https://qiita.com/0ta2/items/c8c63e43ec752d31cdd3
