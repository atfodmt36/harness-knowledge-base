---
title: "Beyond the Prompt: Codex CLI Mastery"
url: "https://codex.danielvaughan.com/2026/05/29/codex-cli-mastery-beyond-the-prompt/"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "service"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Codex CLI", "AGENTS.md", "テスト駆動開発"]
source: "auto"
source_name: "codex.danielvaughan.com"
added_date: "2026-12-14"
space_id: 165
---

# Beyond the Prompt: Codex CLI Mastery

## 概要

使える提案と自律的に機能を出荷できる状態との差はプロンプトではなくハーネスの基盤にある、という観点からCodex CLIの実践を体系化したガイド。AGENTS.mdをエージェントのOSと捉え、その探索階層や書くべき内容、トークン予算への配慮を解説する。あわせて.codexディレクトリ、Skills、サブエージェント、プロファイル、MCPサーバー、検証ループまで、インストール後の習熟に必要な構成要素を扱う。

## 要点

- 成果の差はプロンプトの巧拙ではなく、ディレクトリ構成、AGENTS.md、Skills、サブエージェント、プロファイル、MCPサーバー、検証ループといったインフラにあると位置づける（対象はCodex CLI v0.135.0、2026年5月時点）
- AGENTS.mdはセッション開始時に読み込まれ毎回のAPI呼び出しに含まれるため、削除すると誤った出力を招くルールだけに絞る。ビルド／テストコマンドやファイル配置の規約がその例
- AGENTS.mdの探索はグローバルの~/.codex/からGitルート、サブディレクトリへ連結される階層で、合計サイズの上限はproject_doc_max_bytesで既定32KiB。サブディレクトリ用ファイルでルールを局所化できる
- 『変更のたびにnpm testを実行し失敗を直してから応答する』のような自動検証の指示は都度のプロンプトではなくAGENTS.mdに置くことで、検証ループが常時働く
- プロジェクト直下の.codex/にconfig.tomlやskills/を集約する。SkillはSKILL.mdを含むディレクトリが単位で、tddスキルのように再利用可能な専門手順を切り出せる
- Skillsはagentskills.ioのAgent Skills標準に沿い、SKILL.mdのfrontmatterにはname、description、license、compatibility、metadata、allowed-toolsが使える。同標準はCodex CLIやClaude Codeなど38超のプラットフォームで対応するとされる

## リファレンス

- [Beyond the Prompt: Codex CLI Mastery](https://codex.danielvaughan.com/2026/05/29/codex-cli-mastery-beyond-the-prompt/)
- [Agent Skills標準（agentskills.io）](https://agentskills.io)
- [AGENTS.md](https://agents.md/)
- [OpenAI Codex公式ドキュメント](https://developers.openai.com/codex/)

## 元情報

- https://codex.danielvaughan.com/2026/05/29/codex-cli-mastery-beyond-the-prompt/
