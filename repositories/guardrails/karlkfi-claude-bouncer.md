---
title: "karlkfi/claude-bouncer — コマンド引数を読む5つのPreToolUseガード"
url: "https://github.com/karlkfi/claude-bouncer"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Hooks", "PreToolUse", "ガードレール", "Claude Code", "権限管理", "AI Slop防止", "Stars 14"]
source: "auto"
source_name: "GitHub / karlkfi"
added_date: "2026-12-22"
space_id: 224
---

# karlkfi/claude-bouncer — コマンド引数を読む5つのPreToolUseガード

## 概要

Claude Code向けのPreToolUseガードプラグイン5種を1つのマーケットプレイスにまとめたリポジトリ（Stars 14、2026-12-22時点、MIT。コミット1,005件・リリース36件と小規模ながら作り込みが厚い）。Claude Codeの権限ルールがコマンド名でしか判断できない問題に対し、各ガードはコマンド引数を実際にパースして判断する。workspace-guard（作業領域外の読み書き遮断）、branch-guard（保護ブランチへのコミット/push遮断と安全なコマンドの自動承認）、prod-guard（本番向けkubectl/terraform等の変更操作）、exit-status-guard（パイプやechoで終了ステータスが隠れる書き方の検出）、foreground-guard（メインスレッドを塞ぐポーリング等の検出）の5つ。denyの理由には修正後の書き方そのものを含めてモデルへ返すため、エージェントが自分で直して再試行でき、人間の注意を奪わない。理由つきオーバーライド（pass）と、判断頻度を見る /friction-report も備える。

## 要点

- 権限ルールがコマンド名ベースで文脈を読めない問題を、引数パース型のPreToolUseフックで解く5種のガード集
- deny理由に「どう書き直せば通るか」を含めてモデルへ返す設計で、エージェントが自己修正して再試行し、人間は割り込まれない
- exit-status-guardは「失敗が成功に見える」終了ステータスの隠蔽（パイプ、echo連鎖、; 連結）を検出する珍しい観点のガード
- オーバーライドは理由必須で記録に残り、ガードごとに効く範囲が限定される（break-glassでもmainへのpushは通さない等）
- 5プラグインで共有するシェルパーサを単一実装に統一し、vendoredコピーのドリフトをCIで検出。/friction-reportでルールの当たり具合を計測できる

## リファレンス

- [リポジトリ（karlkfi/claude-bouncer）](https://github.com/karlkfi/claude-bouncer)

## 元情報

- https://github.com/karlkfi/claude-bouncer
