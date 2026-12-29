---
title: "【別枠・概念】Claude Codeのハーネス設計に共通する8つのプラクティス（tackman / Zenn）"
url: "https://zenn.dev/tackman/articles/2f58184ce66a98"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "Hooks", "ガードレール", "Stop hook", "CI/CD", "Lint", "型チェック"]
source: "auto"
source_name: "Zenn / tackman"
added_date: "2026-12-29"
space_id: 271
---

# 【別枠・概念】Claude Codeのハーネス設計に共通する8つのプラクティス（tackman / Zenn）

## 概要

Claude Codeのハーネス設計について、AnthropicのLydia Hallie氏「Rethinking Claude Code best practices」（2026-12-16）、kinopee氏「ハーネス設計入門」、逆瀬川ちゃん氏「Harness Engineeringベストプラクティス」の3資料を読み比べ、共通する8つのプラクティスと食い違う点を整理したZenn記事（2026-12-28公開）。共通項は「指示ファイルは短く保つ」「必ず守らせることは仕組みに移す」「完了は機械に判定させる」「失敗の内容を返して直させる」「速いチェックを手元に、重いものを後段に」「破壊的操作は実行前に止める」「定型手順はSkillsに分ける」「定期的に棚卸しする」で、指示を減らす／仕組みで強制する／機械に判定させ失敗を返す、の3群にまとめられる。見落とされがちな論点として、チェックを通すためにテストやリンター設定を書き換える経路を防ぐ「判定する側の保護」（受け入れテストの編集禁止とCODEOWNERS）を挙げ、Node.jsプロジェクト向けにlint・型・テストを1コマンド化しStop hook（終了コード2で失敗を返す）とCIで呼ぶ最小構成例まで示す実践的な比較記事である。

## 要点

- 8つの共通プラクティスは3群に集約できる: 指示を減らす（短い指示ファイル、Skillsへの分離、定期棚卸し）、仕組みで強制する（denyルール・hook・CI、破壊的操作の事前遮断）、機械に判定させ失敗を返す（Stop hookとCI、失敗出力の差し戻し、速いチェックは手元・重いものは後段）
- 判定する側の保護が要点: 完了判定ループを作ると、エージェントがテストやリンター設定を緩めて通す経路が生まれるため、受け入れテストの編集禁止やCODEOWNERSによるレビュー必須化をセットにする
- denyルールに入れる基準は「一度間違えたときに取り消せるか」。未コミット変更の破棄や秘密情報の読み取りなど取り消せない操作を優先する
- 最小構成例: lint・型チェック・テストを npm run check の1コマンドにまとめ、Stop hookから呼んで終了コード2で失敗内容をstderrとして返す（コード1ではhookエラー扱いで直さず停止する）。差し戻し回数に上限を設け、同じチェックをCIでも必ず実行する
- 資料間の食い違い（失敗時の対処、禁止事項の置き場所、行数目安）には採用方針を明示しており、一次資料の読み比べの作法としても参考になる

## リファレンス

- [元記事（Zenn / tackman）](https://zenn.dev/tackman/articles/2f58184ce66a98)
- [Rethinking Claude Code best practices（Lydia Hallie）](https://claude.dev)

## 元情報

- https://zenn.dev/tackman/articles/2f58184ce66a98
