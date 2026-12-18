---
title: "How to Use Codex CLI | AGENTS.md & config.toml Setup | daglo"
url: "https://daglo.ai/d/en/blog/codex-cli-setup-agents-md-guide-daglo"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "service"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Codex", "AGENTS.md", "MCP"]
source: "auto"
source_name: "daglo.ai"
added_date: "2026-12-14"
space_id: 166
---

# How to Use Codex CLI | AGENTS.md & config.toml Setup | daglo

## 概要

OpenAIの coding agent である Codex CLI を実務で使うためのハーネス構築ガイドである。セッション開始時に読み込む AGENTS.md と config.toml で指示・モデル・承認・サンドボックスを決め、必要時にだけスキルと MCP を読み込む三層構成を解説する。あわせて Claude Code と併用する際に指示の情報源を一つに保つ考え方や、録画した計画会議をタスクブリーフの初稿に変える daglo の活用にも触れている。設定やコマンドは変わりやすいため、導入前に公式ドキュメントで再確認するよう注意している。

## 要点

- ハーネスはモデル周辺の指示・ツール・権限の総体と定義され、3層で構築する：AGENTS.md（指示）、~/.codex/config.toml（モデル・承認挙動・サンドボックス範囲）、スキルとMCP（ツール）
- AGENTS.mdの読込順序はグローバル（~/.codexでAGENTS.override.mdがあれば優先、なければAGENTS.md）、次にリポジトリルートから現在のフォルダへ降りながら各フォルダ1ファイル。合成上限はデフォルト32KiB（project_doc_max_bytes）のため短く保ち、Codexが実際に間違えるルールに絞る
- リポジトリ用AGENTS.mdにはプロジェクトの1行要約と主要フォルダ構成、プロジェクトルール、ビルド／テストコマンド、避けるべき事項を書くのが基本とされる
- スキルは.agents/skills/name/SKILL.mdに名前・説明・手順を書き、通常は名前と説明だけが常時見え、依頼が一致した時だけ全文が読み込まれる。CLIでは/skillsで一覧、$skill-nameで直接呼出、$skill-creatorで対話的に新規作成できる
- MCP接続はconfig.tomlの[mcp_servers.name]で定義する。Claude Code併用時はCodexがAGENTS.md、Claude CodeがCLAUDE.mdを読む違いがある一方、両者は同じAgent Skills標準のSKILL.md形式を使うためワークフローを流用でき、指示の単一の情報源を保つ方法が示される

## リファレンス

- [How to Use Codex CLI | AGENTS.md & config.toml Setup | daglo](https://daglo.ai/d/en/blog/codex-cli-setup-agents-md-guide-daglo)
- [OpenAI Codex Documentation](https://developers.openai.com/codex/)
- [AGENTS.md](https://agents.md/)

## 元情報

- https://daglo.ai/d/en/blog/codex-cli-setup-agents-md-guide-daglo
