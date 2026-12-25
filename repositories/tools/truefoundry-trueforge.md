---
title: "truefoundry/trueforge — LLMを働くエージェントにするオープンソース実行ハーネス"
url: "https://github.com/truefoundry/trueforge"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["ハーネス本体", "ランタイム", "MCP", "Skills", "サンドボックス", "承認", "TypeScript", "Stars約7,400"]
source: "auto"
source_name: "GitHub / TrueFoundry"
added_date: "2026-12-25"
space_id: 243
---

# truefoundry/trueforge — LLMを働くエージェントにするオープンソース実行ハーネス

## 概要

「LLMを働くエージェントに変えるランタイム層」をうたうオープンソースのエージェントハーネス（Stars約7,400、2026-12-25時点、MIT、Releases 383）。モデル呼び出し、MCPツール、スキル、サンドボックス、承認、文脈管理、セッション状態といったエージェント実行ループを丸ごと担い、チャットUI、HTTP API＋TypeScript SDK、埋め込みUI SDKの3形態で提供する。モデル／MCPサーバ／スキル／サンドボックスはカタログ方式で一度設定すればエージェントが選んで使う。ローカルモード（単一プロセス＋SQLite）からホスト型（Postgres＋Redis、Docker Compose／Helm／Railway）まで伸縮し、Claude Managed Agents や deepagents と同一条件でコスト／精度を比べたベンチマークも同梱する。Claude Code のような既製ハーネスを使う側ではなく、自前プロダクトにハーネスを組み込む側の参照実装。

## 要点

- 実行ループの構成要素を一式提供: モデル呼び出し、MCPツール、git管理の SKILL.md スキル（サンドボックス内でオンデマンド読み込み）、サンドボックス実行（Daytona）、ツール承認や利用者への質問といった人間のチェックポイント
- 文脈エンジニアリングの部品としてサブエージェント、遅延ツール読み込み、Code Mode、大規模結果のオフロード、コンパクションを備える
- シークレットはハーネス側に留め、サンドボックスは必要なときだけ用意する設計。セッションはターン・ツール呼び出し・サブエージェント・トークン・所要時間まで後から検査できる
- 定期実行（Schedules）で保存済みエージェントを無人で繰り返し動かせる。OIDCログインは共有デプロイ向けに任意

## リファレンス

- [リポジトリ（truefoundry/trueforge）](https://github.com/truefoundry/trueforge)
- [公式サイト・ドキュメント（trueforge.dev）](https://trueforge.dev)

## 元情報

- https://github.com/truefoundry/trueforge
