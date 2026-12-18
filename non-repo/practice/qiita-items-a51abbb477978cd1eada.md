---
title: "【別枠・概念】AI駆動開発の効果はワークフローで決まる — CI/CDを「実行できる言語化」として育てる（Qiita / NTTドコモソリューションズ）"
url: "https://qiita.com/dsol_524kota/items/a51abbb477978cd1eada"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "concept"
tags: ["別枠", "概念", "AI駆動開発", "CI/CD", "GitHub Actions", "ガードレール", "コードレビュー", "DORA"]
source: "user"
source_name: "Qiita / dsol_524kota（NTTドコモソリューションズ Advent Calendar 2026）"
added_date: "2026-12-14"
space_id: 171
---

# 【別枠・概念】AI駆動開発の効果はワークフローで決まる — CI/CDを「実行できる言語化」として育てる（Qiita / NTTドコモソリューションズ）

## 概要

NTTドコモソリューションズ Advent Calendar 2026 の8日目記事（2026-12-08公開、情報時点は2026-12-02）。仮説は「AI駆動開発の効果が出ないのはAIのせいではなく、AIが働くワークフローが整っていないから」。AIで書く速度は上がったが、確かめて・守って・届ける流れが変わらず、ボトルネックが下流へ移っただけだという診断を、DORA 2024／2025レポートと Faros AI のテレメトリ分析で裏づける。処方箋は、Dev→DevOps→DevSecOps→BizDevSecOps と段階的にAIの居場所とコンテキストを広げることと、CI/CDとリポジトリを「実行できる言語化」として育てること。

## 要点

- DORAの知見: AIはチームを直さず、既にあるものを増幅する。自動テストや速いフィードバックといった制御の仕組みなしに変更量だけ増えると安定性が下がる
- 成功した社内チームの要因もAIそのものではなく、Issue駆動、レビュー文化、ADR、品質ゲートといった土台と、エージェント・スキル・HITLを組み込んだプロセス設計だった。一番の課題はレビュー負荷
- ガードレールは個人の注意力でなくワークフローで作る: エージェントの仕事を Issue→PR→CI→レビュー の流れに乗せれば、何をしたかはPR差分とCI結果としてすべて残る。小さなバッチ（小さいIssue、小さいPR）もAIの差分肥大への対策になる
- CI/CDは「実行できる言語化」: 仕様=テストコード、規約=Linter・フォーマッタ設定、完了の定義=品質ゲートと必須チェック、レビュー観点=PRテンプレートとレビュー指示、作法=AGENTS.md等の設定ファイル、定型業務=GitHub Actions／Agentic Workflows／スキル
- 問いの転換: 「AIでどれだけ速くなったか」ではなく「AIが仕事をできる流れは整っているか、流れ全体として速く・安全に・価値あるものを届けられているか」

## リファレンス

- [原典（Qiita記事）](https://qiita.com/dsol_524kota/items/a51abbb477978cd1eada)
- [関連エントリ: github/gh-aw（Agentic Workflows）](https://github.com/github/gh-aw)

## 元情報

- https://qiita.com/dsol_524kota/items/a51abbb477978cd1eada
