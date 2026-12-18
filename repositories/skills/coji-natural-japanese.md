---
title: "coji/natural-japanese — 仕事の日本語を読みやすく書く・直す Agent Skill（機械検出＋文脈判断）"
url: "https://github.com/coji/natural-japanese"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["日本語", "可読性", "Agent Skills", "lint", "形態素解析", "critical-thinking", "Claude Code", "Stars約2,100"]
source: "user"
source_name: "GitHub / coji"
added_date: "2026-11-25"
space_id: 44
---

# coji/natural-japanese — 仕事の日本語を読みやすく書く・直す Agent Skill（機械検出＋文脈判断）

## 概要

AIに書かせた仕事の日本語（議事録、レポート、技術記事、PR説明文）を読みやすく直す Agent Skill（Stars約2,100、2026-11-25時点、MIT）。設計の核は分担で、疑わしい箇所の検出は形態素解析（SudachiPy）を使う lint.py が機械的に行い、直すかどうかはエージェントが文脈を見て決める（AI は自分の書き癖に気づきにくいので検出を機械に任せる、という理由）。鉄則は「元の文書にない事実・数値・意見・方針は足さない。確信の度合いも変えない」。自然さの点数だけを返す score モードや、文書の中身を決裁者の目で検査する姉妹スキル critical-thinking も同梱する。

## 要点

- 効果の測り方を公開している: 5種の文書×5モデルで太字の使用がスキルなし25本で551か所→スキルあり25本で13か所。newfacts.py で「直した文書にだけある数値・固有名詞」を検出し、情報の足しすぎを機械的に止める
- 検査スクリプト群がそのまま使える: lint.py（--genre tech で技術文書基準、--reading-load で長文・漢字過多の検出）、outline.py、terms.py（専門用語の初出と説明の有無）、calques.py（直訳調の検出）
- 苦手なことも明記: 英語の直訳熟語や名詞化した言い回しは半分ほど見逃す、effort を下げると見逃しが増えるので high 推奨
- critical-thinking は文書の論理（矛盾、根拠のない主張、事実と推論の混在）と前提（そもそも論）を検査し、書き手にしか答えられないことだけ最大3つ聞く。日本語の直しと中身の検査を分けた構成

## リファレンス

- [リポジトリ](https://github.com/coji/natural-japanese)

## 元情報

- https://github.com/coji/natural-japanese
