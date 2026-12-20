---
title: "backnotprop/plannotator — 計画と差分への注釈をエージェントへ返すレビュー面"
url: "https://github.com/backnotprop/plannotator"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["コードレビュー", "プランモード", "Hooks", "人間参加", "認知負荷", "Stars約1.8万"]
source: "auto"
source_name: "GitHub / backnotprop"
added_date: "2026-12-20"
space_id: 211
---

# backnotprop/plannotator — 計画と差分への注釈をエージェントへ返すレビュー面

## 概要

AIコーディングエージェントの計画・仕様・差分を人間がブラウザ上で注釈し、フィードバックをワンクリックでエージェントへ返すローカルなレビュー面（Stars約1.8万、2026-12-20時点、Apache-2.0）。プランモードは各ハーネスのhooksで横取りされ、計画Markdownのレビュー画面が自動で開く。コードレビューでは差分を重要度順の章立てに整理するguided reviewが使える。新たにDecision Inboxが加わり、複数エージェントからの判断依頼・質問・成果物を1か所に集めて非同期に返答できる。人間のレビュー負荷と認知負荷を下げるためのハーネス部品である。

## 要点

- 対応エージェントはClaude Code、Codex、Copilot CLI、Gemini CLI、OpenCode、Kiro、Droid、Amp、DeepSeek Harness、Piなど。インストーラがhooks・スキル・スラッシュコマンドを自動設定する
- 注釈対象は計画・仕様・Markdown・HTML成果物・ライブサイトまで広く、コメントはそのままエージェントの次のターンとして届く
- コードレビューはローカル変更とGitHub PR／GitLab MRの両方に対応し、Git、GitButler、Jujutsu、Perforceを扱える
- Decision Inboxではエージェントのセッションを開いたまま保持せず、返答時に該当セッションへ届くため、待ち時間で人間の作業が塞がれない
- 共有リンクは大きな共有では暗号化してアップロードし7日で失効する。PLANNOTATOR_SHARE=disabledで共有自体を無効化できる

## リファレンス

- [リポジトリ（backnotprop/plannotator）](https://github.com/backnotprop/plannotator)
- [公式サイト](https://plannotator.ai)

## 元情報

- https://github.com/backnotprop/plannotator
