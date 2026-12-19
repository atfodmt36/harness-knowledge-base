---
title: "CodexのAGENTS.mdとは？置き場所と書き方のコツ4選・作り方3ステップ｜ロールジャム"
url: "https://roll-jam.co.jp/blog/codex-agents-md/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "AGENTS.md", "Codex", "スキル"]
source: "auto"
source_name: "roll-jam.co.jp"
added_date: "2026-12-19"
space_id: 204
---

# CodexのAGENTS.mdとは？置き場所と書き方のコツ4選・作り方3ステップ｜ロールジャム

## 概要

OpenAI Codexが作業開始前に読み込むAGENTS.mdについて、置き場所ごとの適用範囲と書き方を解説した入門記事である。置いたフォルダの全作業に共通する決まりだけを短く書き、業務固有の手順はスキルのSKILL.mdへ、細かな基準は別ファイルへ分けるコンテキスト設計を提案する。あわせて共通の完了条件と段階的な報告を明記すること、追加した決まりに日付を残すこと、秘密情報を書かないことなどの運用上の注意を示す。著者が実際に使う短い実例などを通じて、CLAUDE.mdとの併用も含めた実務への落とし込みを紹介している。

## 要点

- AGENTS.mdは置いたフォルダ配下の全作業に毎回適用されるため、共通の決まりだけに絞り短く保つ。業務固有の内容まで詰め込まないことが前提になる
- 何をしてほしいかだけでなく、何が確認できたら完了かという共通の完了条件と、段階ごとの報告まで明記すると検証の抜け漏れを減らせる
- 特定業務の進め方・判断基準・その業務だけの完了条件はスキルのSKILL.mdへ分離し、AGENTS.mdには手順書への案内だけを残す
- 詳しい点検項目やデザイン基準・見本は別ファイルにして手順書から読ませ、案件ごとの原稿や数値は案件フォルダに置くことでコンテキストを階層化する
- 追加した決まりには日付と元の指示を添えて経緯を残し、パスワードやAPIキーなどの秘密情報はAGENTS.mdに書かない
- CodexとClaude Codeのスキルはいずれも公開規格Agent Skillsに沿っており、作りの基本は共通していると説明される

## リファレンス

- [原典：CodexのAGENTS.mdとは？置き場所と書き方のコツ4選・作り方3ステップ｜ロールジャム](https://roll-jam.co.jp/blog/codex-agents-md/)
- [OpenAI Codex：AGENTS.mdガイド](https://developers.openai.com/codex/guides/agents-md/)
- [Agent Skills公式サイト](https://agentskills.io/)

## 元情報

- https://roll-jam.co.jp/blog/codex-agents-md/
