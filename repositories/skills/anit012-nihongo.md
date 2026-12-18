---
title: "AnIT012/nihongo — AIの手直しを減らす日本語ガード（0トークン検査＋Hook＋個人ルール）"
url: "https://github.com/AnIT012/nihongo"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["日本語", "可読性", "ガードレール", "Hooks", "GitHub Actions", "MCP", "Claude Code", "Stars約320"]
source: "user"
source_name: "GitHub / AnIT012"
added_date: "2026-11-25"
space_id: 45
---

# AnIT012/nihongo — AIの手直しを減らす日本語ガード（0トークン検査＋Hook＋個人ルール）

## 概要

AIの出力への手直しを減らすための日本語ガード（ルールブック兼エージェントスキル、Stars約320、2026-11-25時点、MIT）。過剰な敬語や意味のズレを防ぎ、自分の書き方を残す。構成は4部品: 普段使いの軽量ルール Lite（約1,200字）、場面別手引き22本を持つ Full、原文と編集後を比べて日時・数字・否定・条件・「必ず」のような確度表現のズレを AI トークンを使わず検出する CLI の nihongo-check、そして会話で育てる個人ルール Personal（profile.md、反映は本人の承認制＝HITL）。nihongo-check は Claude Code の Hook（PostToolUse で終了コード2で通知）や GitHub Actions に組み込める。

## 要点

- Hooks テーマと直結: AI が文章を直した直後に Hook で意味ズレを機械検査し、「15時までに必ず」が「16時までに」に化けたらその場で止める。生成の質ではなく編集の安全性を仕組みで担保する発想
- Personal の運用が丁寧: 候補は受信箱（inbox）に溜めるだけ、profile.md 本体への反映は本人承認後のみ。個人情報は機械的に自動ブロックし、casual の癖を formal 場面に持ち込まない分離もある。MCP サーバ（nihongo-mcp）から確認・承認・削除までできる
- 評価の開示が正直: 推敲系の別スキルとの目隠し比較で「依頼どおりか」は勝ち越し、「自然さ」は相手が勝ち越し、と負けも書く。判定者が作者側の AI である留保つき
- 導入の軽さ: Web版は WEB.md をカスタム指示に貼るだけでも始められ、スキル導入は npx skills add AnIT012/nihongo。依存ゼロ（Python 標準ライブラリのみ）で外部送信なし

## リファレンス

- [リポジトリ](https://github.com/AnIT012/nihongo)
- [公式サイト](https://anit012.github.io/nihongo/)

## 元情報

- https://github.com/AnIT012/nihongo
