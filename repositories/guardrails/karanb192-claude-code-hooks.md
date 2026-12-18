---
title: "karanb192/claude-code-hooks — テスト済み hooks 22プラグインのマーケットプレイス（安全・コスト・可観測性）"
url: "https://github.com/karanb192/claude-code-hooks"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["hooks", "Claude Code", "Codex", "PreToolUse", "ガードレール", "OWASP", "プラグイン", "Stars約590"]
source: "user"
source_name: "GitHub / Karan Bansal（ArmorCode Head of AI）"
added_date: "2026-11-30"
space_id: 82
---

# karanb192/claude-code-hooks — テスト済み hooks 22プラグインのマーケットプレイス（安全・コスト・可観測性）

## 概要

Claude Code と Codex CLI 向けに、テスト済みの hooks をプラグイン単位で入れられるマーケットプレイス形式のリポジトリ（Stars約590、2026-11-30時点、MIT）。アプリケーションセキュリティ企業 ArmorCode の Head of AI である作者が、モデルではなく通常のコードで許可・拒否を決める点にこだわって作った。安全系の guard pack（危険コマンド遮断、シークレット保護、git安全、テスト無効化の防止、自らのガード設定を守る config-guard）に加え、CLAUDE.md 等の指示ファイルに隠れた指令があればセッションをロックする instructions-audit、コスト・文脈の可観測性プラグインなど計22プラグインを収録。各フックは OWASP LLM Top 10 に対応付けされ、README のテストバッジは4,253件通過を表示する。パターンマッチの限界（サンドボックスではないこと）も正直に明記されている。

## 要点

- guard pack の PreToolUse 群: block-dangerous-commands（rm -rf ~、フォーク爆弾、curl|sh、main への force push）、protect-secrets（.env 等の読み取り・編集・持ち出し）、git-safety（ブランチ対応の git ガード）、protect-tests（テスト削除・skip 化による『見せかけのグリーン』を止める）
- config-guard + config-watch の対が『ガード自身を守る』: エージェントが自分の hooks/settings を書き換えることを遮断し、セッション中の設定変更を可視化する。設定ファイル経由の攻撃（CHAINDROP ワーム、CVE-2026-25725）を動機として明示
- instructions-audit: InstructionsLoaded で検知し UserPromptSubmit/PreToolUse で執行する2段構えで、不可視Unicodeや秘密情報の窃取指令など隠れた指令を含む指示ファイルを検出したら人間が直すまでセッションをロック
- 判断はモデルの外の通常コードで行うため、同じコマンドには常に同じ答えが返り、プロンプトインジェクションで言いくるめられない。ブロック時は理由がエージェントへ返る
- 安全レベルは block だけでなく ask（確認プロンプト）も選べ、ガードが失敗したときの扱い（fail-open/closed）も文書化。Codex CLI でもプラグインとして導入でき、承認済みでない hooks は Codex 側がスキップする点まで案内がある
- 限界の明記が信頼材料: パターン規則は回避され得る（作者自身がシークレット検査の回避法を2件発見）、ディスク上に既にある悪性の SessionStart フックは止められない。スコープ付き認証情報やサンドボックスと併用する前提

## リファレンス

- [リポジトリ（karanb192/claude-code-hooks）](https://github.com/karanb192/claude-code-hooks)
- [紹介: Daily Drop Nov 15, 2026（AI Tool Tracker）](https://aitrackertool.dev/drop-2026-11-15)

## 元情報

- https://github.com/karanb192/claude-code-hooks
