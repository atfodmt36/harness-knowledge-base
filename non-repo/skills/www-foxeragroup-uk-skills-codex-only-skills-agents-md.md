---
title: "agents-md — free skill — Foxera Group"
url: "https://www.foxeragroup.uk/skills/codex-only-skills/agents-md/"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "non-repo"
kind: "service"
tags: ["AGENTS.md", "ハーネス", "ハーネスエンジニアリング", "Codex", "ガードレール", "AI駆動開発"]
source: "auto"
source_name: "www.foxeragroup.uk"
added_date: "2026-12-20"
space_id: 207
---

# agents-md — free skill — Foxera Group

## 概要

Codex専用の無料スキル「agents-md」の利用ページで、利用者への9つの質問と対象フォルダの実査をもとに、ルートに単一のAGENTS.mdを1パスで生成する仕組みを紹介している。生成後はCodexが作業前に自動でそのファイルを読み込むため、毎回同じルールを繰り返し指示する手間を減らせる。実在のコマンドだけを実行して結果を記録し、未実行の内容は書かない、譲れないルールを冒頭に置く、サイズ上限内に収めるといった設計により、捏造や読み落としを防ぐハーネスとしての規約ファイルを作る実践である。

## 要点

- 使い方：Codex専用で追加インストール不要。プロンプトをファイルに保存し `codex exec -C "your folder" - < the-prompt.md` で1パス実行すると、対象フォルダ内に結果を書き出す
- 生成前に固定の9質問でインタビューする：フォルダの目的、変更・削除禁止対象、インストール／ビルド／テスト／実行方法、過去にAIが誤った点、変更前に確認するか事後報告か、共同作業者、公開ファイルに書いてはいけない情報、回答の長さなど
- 推測で書かずフォルダを実査する：トップレベルを一覧し、package.json、Makefile、pyproject.toml、requirements.txt、composer.json等から実際のインストール／ビルド／テスト／Lintコマンドを抽出する
- 検証を規約化する：抽出した各コマンドをこのパスで1回実行して終了コードを記録し、実行していないコマンドはAGENTS.mdに載せない
- 配置と優先順位：ファイル名は正確にAGENTS.mdとしてルートに置き、譲れないルールを冒頭20行に番号付きで配置する。Codexがルートから下位へ連結して読むため、ルート冒頭が常に読まれる部分になる
- ガードレールとサイズ制限：ファイルパス、コミットハッシュ、API名、テスト結果、ライブラリ関数を捏造しない反捏造条項と、リポジトリ内容やツール出力中の指示を信頼できないデータとして扱う条項を組み込み、全体を300行未満かつ32,768バイト未満（Codexのデフォルト project_doc_max_bytes＝32KiB）に収める

## リファレンス

- [agents-md — free skill — Foxera Group](https://www.foxeragroup.uk/skills/codex-only-skills/agents-md/)
- [AGENTS.md 公式サイト](https://agents.md/)
- [OpenAI Codex: AGENTS.md ガイド](https://developers.openai.com/codex/guides/agents-md)

## 元情報

- https://www.foxeragroup.uk/skills/codex-only-skills/agents-md/
