---
title: "Yeachan-Heo/oh-my-claudecode — チーム前提のマルチエージェント編成レイヤー"
url: "https://github.com/Yeachan-Heo/oh-my-claudecode"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["oh-my-claudecode", "OMC", "マルチエージェント", "team", "autopilot", "ralph", "Stars約4.1万"]
source: "user"
source_name: "GitHub / Yeachan Heo"
added_date: "2026-11-25"
space_id: 16
---

# Yeachan-Heo/oh-my-claudecode — チーム前提のマルチエージェント編成レイヤー

## 概要

Claude Code向けのチーム前提マルチエージェント編成レイヤー（Stars約4.1万、2026-11-25時点、MIT）。「Claude Codeを覚えなくていい、ただ使うだけ」が標語で、/team による段階パイプライン（team-plan→team-prd→team-exec→team-verify→team-fixのループ）、/autopilot、/ralph などの実行モードを備える。tmux上のCLIワーカーとして Codex や Gemini を混成させる使い方もでき、別モデルへの相談（omc ask）やレート制限待ち、通知連携などの運用道具も厚い。Codex版の oh-my-codex も同じ作者から出ている。

## 要点

- Team が正規の編成面: セッション内のネイティブチーム実行と、tmuxでCLIワーカーを起動する omc team は別ランタイムとして区別されている
- 要求が曖昧なときは /deep-interview がソクラテス式質問で前提を炙り出し、明確さを測ってから実行に移す
- autopilot には段階プロファイル（ralplan→execution→qa 等の許可された並び）を設定ファイルで定義できる
- 無人実行の前に危険を走査する omc lookout scan のような安全側の道具もある（助言のみ、strict時は高リスクで終了コード1）

## リファレンス

- [リポジトリ](https://github.com/Yeachan-Heo/oh-my-claudecode)
- [Codex版 oh-my-codex](https://github.com/Yeachan-Heo/oh-my-codex)

## 元情報

- https://github.com/Yeachan-Heo/oh-my-claudecode
