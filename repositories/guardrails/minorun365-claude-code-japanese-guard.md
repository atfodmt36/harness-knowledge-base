---
title: "minorun365/claude-code-japanese-guard — 応答が英語になったら日本語で書き直させる Stop hook"
url: "https://github.com/minorun365/claude-code-japanese-guard"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["hooks", "Stop hook", "日本語", "日本語の可読性", "Claude Code", "ガードレール", "Stars約286"]
source: "user"
source_name: "GitHub / minorun365"
added_date: "2026-12-01"
space_id: 86
---

# minorun365/claude-code-japanese-guard — 応答が英語になったら日本語で書き直させる Stop hook

## 概要

Claude Codeの応答が英語に切り替わったとき、日本語で書き直すよう差し戻すStop hookのリポジトリ（Stars約286、2026-12-01時点、Apache-2.0）。CLAUDE.mdに「日本語で応答する」と書いても、長い作業や英語のツール出力の直後には英語の報告が返ることがあるため、ターンの終わりに本文を機械的に検査する。重点テーマである「Hooksの活用」と「日本語の可読性」が交わる小さく鋭い部品で、Python 3だけで動き追加パッケージは不要。

## 要点

- 判定は文字数ベース: そのターンで書いた本文の英字が日本語の3倍を超えたら終了を止め、日本語で書き直すよう差し戻す。差し戻しは1ターンに1回までで無限ループにならない
- 検査対象は3つ: 最後のツール呼び出し後の最終回答、ツール間の途中報告（複数行・長文）、デスクトップアプリの wrap_up ツールが出す「次の一手」のまとめ・質問・ボタン（こちらは PreToolUse で表示前に止める）
- コードブロック、インラインコード、URL、Markdownリンクは数えないため、英語のコマンドや英文の下書きを見せる応答は差し戻されない。英字25文字未満とJSONだけの回答も対象外
- 閾値は環境変数で調整できる（最小英字数、途中報告用の閾値、比率3倍、無効化スイッチ等）。過去セッションの記録を渡して英語主体だったターンを事後確認する --check モードとテストも同梱

## リファレンス

- [リポジトリ（minorun365/claude-code-japanese-guard）](https://github.com/minorun365/claude-code-japanese-guard)

## 元情報

- https://github.com/minorun365/claude-code-japanese-guard
