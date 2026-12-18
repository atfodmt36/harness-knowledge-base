---
title: "Claude Code 公式ガイド「Automate actions with hooks」— 決定論的ガードレールの原典"
url: "https://code.claude.com/docs/en/hooks-guide"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "non-repo"
kind: "service"
tags: ["Hooks", "Claude Code", "ガードレール", "PreToolUse", "PostToolUse", "公式ドキュメント"]
source: "user"
source_name: "Claude Code 公式ドキュメント（Anthropic）"
added_date: "2026-11-25"
space_id: 48
---

# Claude Code 公式ガイド「Automate actions with hooks」— 決定論的ガードレールの原典

## 概要

Anthropic公式の hooks 実践ガイド。hooks はライフサイクルの決まった時点でユーザー定義のシェルコマンドを必ず実行する仕組みで、LLM の判断に頼らずプロジェクトルールを決定論的に強制できるのが核心にある。ガイドは settings ファイルへの hooks ブロック追加から始め、入力待ち通知、編集後の自動フォーマット、保護ファイルの編集ブロック、コンパクション後の文脈再注入、設定変更の監査ログ、権限プロンプトの自動承認まで、コピペで使える設定例を一通り収録する。判断が必要な場面には、Claude モデルに条件を評価させるプロンプト型・エージェント型フックも使える。

## 要点

- 決定論的制御が本質: 「LLM が選んで実行する」のではなく「必ず起きる」。ルールの強制、定型作業の自動化、既存ツールとの連携に使う。判断が要る場合は prompt 型 / agent 型フックでモデルに評価させる
- 可読性と AI Slop 対策の基本形: PostToolUse（matcher は Edit|Write）で編集されたファイルのパスを jq で取り出して Prettier を毎回実行する。整形のばらつきを発生源で消せるので、レビューでスタイルを指摘する負荷自体がなくなる
- ガードレール: PreToolUse のスクリプトが .env / package-lock.json / .git 配下への編集を終了コード 2 でブロックし、理由は Claude にフィードバックされて別の手を考え直す。ただしシェル経由の変更までは塞げないため、permissions.deny やサンドボックスと重ねる前提になっている
- 文脈の維持: SessionStart の compact マッチャーで、コンパクション（要約で文脈が削れる処理）の直後にプロジェクト規約や直近コミット（git log の出力など）を stdout から再注入できる
- 権限の自動化は絞る: PermissionRequest フックは JSON の決断を返すことで特定のプロンプトだけ自動承認できるが、matcher を広げると全ツールの承認を素通りさせるため、対象を最小限に保つよう警告している
- ConfigChange フックで設定・スキルファイルの変更を監査ログに残せる（ブロックも可能）。イベントの全仕様は Hooks リファレンス側にあり、フックが利用者の権限と資格情報で動く点もセキュリティ上の注意として明記されている

## リファレンス

- [原典（公式ガイド: Automate actions with hooks）](https://code.claude.com/docs/en/hooks-guide)
- [Hooks リファレンス（全イベント・入出力仕様）](https://code.claude.com/docs/en/hooks)
- [実装リファレンス: claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery)

## 元情報

- https://code.claude.com/docs/en/hooks-guide
