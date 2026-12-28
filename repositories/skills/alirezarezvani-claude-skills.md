---
title: "alirezarezvani/claude-skills — 435スキルと137エージェントを13プラットフォームへ配るスキル集"
url: "https://github.com/alirezarezvani/claude-skills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["スキル", "プラグイン", "Claude Code", "Codex", "CI/CD", "コードレビュー", "Stars約3.2万"]
source: "auto"
source_name: "GitHub / alirezarezvani"
added_date: "2026-12-28"
space_id: 263
---

# alirezarezvani/claude-skills — 435スキルと137エージェントを13プラットフォームへ配るスキル集

## 概要

Claude Code、Codex、Gemini CLI、Cursor等13のエージェント向けに、435の本番向けスキル、137のエージェント、コマンドや参照資料を束ねた大規模スキル集（Stars約3.2万、Forks約4,300、2026-12-28時点、MIT）。中核はエンジニアリング領域で、アーキテクチャ、コードレビュー、TDD、DevOps、セキュリティ、QAに加え、エージェント設計、RAG、MCP、CI/CD、評価（evals）を含む高度スキル群がある。各スキルはSKILL.md、標準ライブラリのみのPythonツール、テンプレート／チェックリストで構成され、平易な指示で実際に読み込まれるかをテストして結果を公開している点が、巨大スキル集の品質担保の実例になる。

## 要点

- ドメイン別プラグインとして導入する設計（engineering-skills、engineering-advanced-skills等）。単体でもPlaywrightテストキット、自己改善エージェント、計画を問い詰めるgrill-me等が入る
- 注目スキル: agent-run-forensics（エージェントの実行記録と自己申告の食い違いをセッション記録から検査）、human-gate（指名した人のレビューとブロッカー解消まで出荷を止める）、skill-retro（過去セッションの証拠からスキル改善案を出す）
- スキル著述標準（SKILL-AUTHORING-STANDARD）とパイプラインを持ち、スキルのセキュリティ監査スキルも同梱する。ハーネスのガイド側を量産・検証する運用例
- 変換スクリプトで他ツール形式へ展開し、Codexではプラグインマーケットプレイス経由でも導入できる。Windowsではシンボリックリンク前提の注意書きがある

## リファレンス

- [リポジトリ（alirezarezvani/claude-skills）](https://github.com/alirezarezvani/claude-skills)

## 元情報

- https://github.com/alirezarezvani/claude-skills
