---
title: "【別枠・実践】Claude Codeのハーネスエンジニアリング — 7つの置き場の組み方とSaixの実例（AIエージェント研究所）"
url: "https://saix.co.jp/harness-engineering-claude/"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践", "ハーネスエンジニアリング", "Claude Code", "hooks", "権限", "CLAUDE.md", "ガードレール"]
source: "user"
source_name: "Saix / AIエージェント研究所"
added_date: "2026-12-06"
space_id: 121
---

# 【別枠・実践】Claude Codeのハーネスエンジニアリング — 7つの置き場の組み方とSaixの実例（AIエージェント研究所）

## 概要

Claude Codeのハーネスを「どこに書けば守られるか」で整理した日本語の実践ガイド。置き場を7つ（CLAUDE.md、ルール、スキル、サブエージェント、設定とMCP、権限、フック）に分け、「読ませる（説得）」置き場と「読まなくても止める（強制）」置き場の違いを軸に、毎回の前提は指示書とルールへ、決まった作業はスキルと係へ、絶対に止めたいことは権限とフックへ振り分ける原則を示す。架空の会社の練習用フォルダに7つを実際に組み、ウェブ版でも禁止リストが機密の読み取りを止めるまでを画面で示し、組んだのに止まらなかった失敗と、失敗を決まりに育てる運用も載せる。著者のSaix自身の実物（伏せ字抜粋と2026年11月時点の数字）と、同じハーネスをCodex・GitHub Copilotへ写す方法も含む。

## 要点

- 核心は足し算ではなく振り分け: 破られて困るものだけを強制の置き場（権限の deny と PreToolUse フック）へ、それ以外は説得の置き場へ。CLAUDE.mdに「読むな」と書いても機械では止まらない
- 事故で見る置き場選び: 機密の読み取りは権限、公開回数の上限はフック、番号の振り間違いはルールとスキル、本人の見落としは読み取り専用の係、外部サービスへの書き込みはMCP設定の確認、という対応表が実務的
- 組む順番: 初日は CLAUDE.md（前提30行ほど）と禁止リスト、1週目にルールとスキル、同じ間違いを3回したら文章をやめてフックへ、毎月は読み込み量と使っていない係を棚卸しする
- 置いたら終わりではない: 止まるはずの操作を1回流して止まった画面を見るまでが組む作業。確認は /context all、/permissions、/hooks 等の一覧と、実際に止まる画面の2点で行う
- 使う場所で効く置き場が違う: ウェブ版には自分のPCの ~/.claude は届かず、全員に効かせたい決まりはリポジトリ側に置く。チャット版には権限とフックに当たるものがない

## リファレンス

- [原典（Saix / AIエージェント研究所）](https://saix.co.jp/harness-engineering-claude/)
- [Anthropic: 長時間実行Agentのハーネス設計](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Claude Code 公式 hooks ガイド](https://code.claude.com/docs/en/hooks-guide)

## 元情報

- https://saix.co.jp/harness-engineering-claude/
