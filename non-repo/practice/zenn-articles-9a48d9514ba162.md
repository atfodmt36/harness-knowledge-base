---
title: "【実践事例・公開リポジトリなし】ハーネスは薄くすべき？52本のSkillと800コミット分のハーネスを見直して気づいた「残すべきもの」（FLINTERS）"
url: "https://zenn.dev/flinters_blog/articles/9a48d9514ba162"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践事例", "ハーネス見直し", "harness-audit", "hooks", "Eval", "Claude Code"]
source: "user"
source_name: "Zenn / FLINTERS（野崎）"
added_date: "2026-12-11"
space_id: 148
---

# 【実践事例・公開リポジトリなし】ハーネスは薄くすべき？52本のSkillと800コミット分のハーネスを見直して気づいた「残すべきもの」（FLINTERS）

## 概要

FLINTERSのエンジニアが、skill 52本・800コミット超まで育てた個人ハーネス（CLAUDE.md、rules、skills、hooks）を、Anthropic公式の harness-audit と poteto の監査プロンプト（自然言語を負債とみなし型・Linterへ置換、または外して挙動を比べる）で棚卸しした実践記録。3日で65コミット、挙動比較ベンチマークでセッション600本超・API換算500ドル超をかけた結果、残すべきものは「モデルが知りようのない固有の業務フローと好み」と「機械的に判定できるルールを守る Hooks」の2つに絞られた。Anthropic の Unhobbling 記事と Microsoft FreeHand を、日本の実務側から検証した位置づけの記事。

## 要点

- 実装手順の skill 群を外して実チケットを回すと、時間と費用は約3分の1に減り、結果の差は誤差の範囲。一般的な進め方・ベストプラクティスは現行モデルが学習済みで、文章で載せる意味が薄い
- 常時ロードの rules を全て外して困ったのは「意図の判断」と「社外向けの文体」だけ。残す価値があるのは、モデルが外から知りようのない固有の業務フロー（チームのコード規約、チケット更新やリリース等の固有手順）と好み
- 機械的に判定できるルールは文章から消して Hooks・型・Linter へ移す。コミット規約の確認を Hook 化すると、rules を外した状態でも発火時にモデルが自分から規約ファイルを探して読んだ。Hooks は進め方を決めず、発火しない限り文脈も使わない
- ハーネスの文章の仕分けは3つの問い: システムプロンプトやコードと被っていないか／機械的に判定できるものではないか／自分の業務固有の知識か
- Eval は作り込みすぎない: 重いベンチマークはばらつきに埋もれた。代わりに「ダメ出しを受けた記録を1行ログに貯め、週次の定期タスクで採点と突き合わせ、食い違った事例だけ人に OK/NG を聞いて採点基準の見本を育てる」軽いループを運用

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/flinters_blog/articles/9a48d9514ba162)
- [Anthropic: Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses)
- [関連リポジトリ: microsoft/FreeHand](https://github.com/microsoft/FreeHand)

## 元情報

- https://zenn.dev/flinters_blog/articles/9a48d9514ba162
