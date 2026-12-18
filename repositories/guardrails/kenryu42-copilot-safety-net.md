---
title: "kenryu42/copilot-safety-net（CC Safety Net）— 破壊的コマンドを PreToolUse で意味解析して止める安全網"
url: "https://github.com/kenryu42/copilot-safety-net"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Hooks", "ガードレール", "PreToolUse", "Claude Code", "Codex", "GitHub Copilot"]
source: "user"
source_name: "GitHub / kenryu42"
added_date: "2026-11-25"
space_id: 49
---

# kenryu42/copilot-safety-net（CC Safety Net）— 破壊的コマンドを PreToolUse で意味解析して止める安全網

## 概要

コーディングエージェント CLI 向けのプラグインで、破壊的な git / ファイルシステムコマンドを実行前に捕まえる「安全網」。CLAUDE.md や AGENTS.md のソフトな指示だけでは、rm -rf ~/ や git checkout -- で数時間分の作業が消えた実害があったことが開発のきっかけ。PreToolUse フックでコマンドを意味解析し、危険なものだけを遮断する。Claude Code のほか Codex、GitHub Copilot CLI、Gemini CLI など複数のエージェント CLI に対応する。

## 要点

- deny ルール（ワイルドカード照合）との違いは意味解析: フラグ順序の入れ替え（rm -r -f /）、余分な空白、sh -c のようなシェルラッパー（最大10段まで再帰的に解析）、python -c のようなインタプリタのワンライナーといった、パターン照合のすり抜けを検出する
- サンドボックスが通すものを止める: git reset --hard、git checkout -- .、git stash clear、git push --force、rm -rf . は作業ディレクトリ内の操作としてサンドボックスでは許可されがちだが、本プラグインはブロックする。防御は deny ルール＋サンドボックスとの多層化が推奨されている
- PreToolUse は権限システムより前に走るため、deny ルールの設定ミスがあっても最後の砦になる。一方で git checkout -b（ブランチ作成）や rm -rf /tmp/cache のような安全な操作は通し、過剰ブロックで作業を止めない判定をする
- 運用機能も揃う: STRICT モード（解析できないコマンドを fail-closed で遮断）、PARANOID モード、カスタムルール、シークレットのマスキング、監査ログ。doctor コマンドで導入状態を診断し、explain で個別コマンドの判定理由を追える

## リファレンス

- [リポジトリ（kenryu42/copilot-safety-net）](https://github.com/kenryu42/copilot-safety-net)
- [関連: Claude Code 公式 hooks ガイド](https://code.claude.com/docs/en/hooks-guide)

## 元情報

- https://github.com/kenryu42/copilot-safety-net
