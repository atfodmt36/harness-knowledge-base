---
title: "Leonxlnx/cinetic — コーディングエージェントにモーションデザインを監督させるスキル（Cinetic Studio）"
url: "https://github.com/Leonxlnx/cinetic"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["モーションデザイン", "Agent Skills", "Claude Code", "Codex", "Remotion", "動画生成", "Stars約1.6万"]
source: "auto"
source_name: "GitHub / Leonxlnx"
added_date: "2026-12-31"
space_id: 281
---

# Leonxlnx/cinetic — コーディングエージェントにモーションデザインを監督させるスキル（Cinetic Studio）

## 概要

コーディングエージェントにプロダクトのローンチ映像やモーションデザインを「監督」させるためのモーションデザインスキル Cinetic Studio を中心とするリポジトリ（Stars約1.6万、Forks約1,050、2026-12-31時点、MIT、TypeScript製）。ブリーフを渡すとエージェントが脚本を書き、アートワークをアニメーションさせ、音楽に合わせて編集し、書き出しをチェックするところまで進め、映像と変更可能なコードの両方が得られる。導入は `npx skills add Leonxlnx/cinetic --skill cinetic-studio` で、Codex CLIとClaude Code向けのプラグイン（旧Cinetic 2 Remotionキット同梱）も提供される。リポジトリにはスキルの評価用 evals（分離コピーでのコンポジタ・レタリング・音声比較・エンコード・書き出しレビューのテスト）も含まれ、スキルの品質検証まで含めた構成になっている。週次トレンドでは1週間で約8,400 Starsを集めた（Ageshio週次ダイジェスト Dec 21–27, 2026）。

## 要点

- ブリーフから脚本・アニメーション・音楽同期・書き出しチェックまでをエージェントが担い、成果物は映像と編集可能なコードの両方で得られる
- 導入は `npx skills add Leonxlnx/cinetic --skill cinetic-studio`。Codex CLI / Claude Code のプラグインとしても配布され、Remotionキットが同梱される
- スキル本体に evals（分離環境でのテスト一式）が付属し、コンポジタやレタリング、音声比較、エンコード、書き出しレビューまで自動検証できる
- タイミング編集（ナレーションの単語ごとにタイミングを合わせる phrasing エディタ）やペースレビューなど、映像制作の判断をエージェントが扱える道具立てが揃う

## リファレンス

- [リポジトリ（Leonxlnx/cinetic）](https://github.com/Leonxlnx/cinetic)
- [週次トレンドダイジェスト（Ageshio, Dec 21–27 2026）](https://ageshio.dev/weekly/2026-W52/)

## 元情報

- https://github.com/Leonxlnx/cinetic
