---
title: "Can SKILL.md Give Your Coding Agent a Senior Engineer’s Mindset? I Put pstack to the Test"
url: "https://builder.aws.com/content/3Nmb7j3CnTBfxMuyyrewuQFlO68/can-skillmd-give-your-coding-agent-a-senior-engineers-mindset-i-put-pstack-to-the-test"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "service"
tags: ["ハーネス", "AI駆動開発", "テスト駆動開発", "ガードレール", "SKILL.md", "Claude Code"]
source: "auto"
source_name: "builder.aws.com"
added_date: "2026-12-22"
space_id: 221
---

# Can SKILL.md Give Your Coding Agent a Senior Engineer’s Mindset? I Put pstack to the Test

## 概要

コーディングエージェントをモデルとハーネスの組み合わせと捉え、ハーネス層で動作するプラグインpstackを検証した記事である。pstackはSKILL.mdを入口とするMarkdownファイル群で、シニアエンジニアの再現・原因証明・テスト先行・検証という進め方をエージェントに守らせる。調査から出荷までを担う22のプレイブックが用意され、コマンドで起動すると完了まで手順を繰り返す。ただし提供できるのは働き方とガードレールであり、業務ロジックの理解や機能設計は代替できないと位置づけている。

## 要点

- コーディングエージェントはモデルとその外側のハーネスからなり、pstackはハーネス層に入って「何を作るか」ではなく「どう働くか」を規定するプラグインである
- 実体はMarkdownファイル群で、入口スキルpoteto-mode/SKILL.md（約1,700語）がルール・質問すべき場面・プレイブック一覧を示すルールブックとなり、原則や技法もスキルとして構成される
- 中核の流儀は「まず再現する、原因を証明する、テストを先に書く、検証する」であり、シニアエンジニアの手順を明文化したもの
- タスク種別ごとのステップ計画であるプレイブックは22種あり、調査・修正・構築・出荷と長時間セッションを、理解→修正／構築→出荷の段階でカバーする。出荷にはswarm-verify後に無監督でマージするAutopilot-fullと、マージ前に止まるAutopilot-stackがある
- 起動は明示的で、Claude Codeでは/pstack:poteto-modeと入力したときだけ動き、以降はエージェントがファイルを読み、プレイブックのステップを完了までループする
- チームはシニアのワークフローとガードレールを即座に得られ、ジュニアも習慣を学べる一方、業務ロジックの理解や機能設計そのものは代替できない

## リファレンス

- [Can SKILL.md Give Your Coding Agent a Senior Engineer’s Mindset? I Put pstack to the Test (builder.aws.com)](https://builder.aws.com/content/3Nmb7j3CnTBfxMuyyrewuQFlO68/can-skillmd-give-your-coding-agent-a-senior-engineers-mindset-i-put-pstack-to-the-test)

## 元情報

- https://builder.aws.com/content/3Nmb7j3CnTBfxMuyyrewuQFlO68/can-skillmd-give-your-coding-agent-a-senior-engineers-mindset-i-put-pstack-to-the-test
