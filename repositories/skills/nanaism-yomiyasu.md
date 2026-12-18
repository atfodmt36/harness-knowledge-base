---
title: "nanaism/yomiyasu — AI生成の日本語を自然な日本語へ推敲する Agent Skill"
url: "https://github.com/nanaism/yomiyasu"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["日本語", "可読性", "Agent Skills", "推敲", "AI Slop対策", "lint", "Claude Code", "Codex", "Stars約3,500"]
source: "user"
source_name: "GitHub / nanaism（ALGO ARTIS）"
added_date: "2026-11-25"
space_id: 46
---

# nanaism/yomiyasu — AI生成の日本語を自然な日本語へ推敲する Agent Skill

## 概要

AIが生成した日本語の不自然な比喩、曖昧な主述関係、不要な装飾を直し、読みやすい文章に整える Agent Skill（Stars約3,500、2026-11-25時点、MIT）。対象は技術記事、設計書・仕様書、PR説明文、社内レポートなどの実務文書。推敲は7つの変換原則（主述・修飾・条件の点検、擬人化の整理、比喩を平易な言葉へ、情報を勝手に足さない、文長・読点・装飾の調整など）で行い、「原文にない内容を足さない」ことを最優先にする。スキル本体に加え、表現と書式を検査する lint、推敲前後の比較、任意のフックまで付属ツールとして同梱する。Claude Code、Codex、Cursor 等に対応し、本体を入れられない環境向けの mini / pocket 版もある。

## 要点

- AI日本語の典型的な読みにくさを3型に整理: 主述関係の曖昧さと非生物主語、形式の偏重による情報密度の低下、間を作るだけの読点と決まった形（太字ラベル＋コロン、否定対比の2文分割など）
- 誠実な設計: 読み取れない箇所は書き換えず書き手に確認点として報告する。過去版では After に原文にない内容を足していた反省を README に明記し、2.0.0 で「決められない所は作り足さず残す」方針に変えた経緯も公開している
- 検査の分担: yomiyasu_lint.py が表現と書式を機械的に検査し、yomiyasu_diff.py が推敲で意味が変わる恐れのある所を出す。判断はスキル、検出は道具、という分担
- 導入は npx skills add nanaism/yomiyasu、gh skill install、Claude Code プラグインなど複数経路。導入済みスキル同士の干渉についての注意書きもある

## リファレンス

- [リポジトリ](https://github.com/nanaism/yomiyasu)

## 元情報

- https://github.com/nanaism/yomiyasu
