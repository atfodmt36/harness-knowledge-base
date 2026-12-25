---
title: "code-yeongyu/oh-my-openagent（OmO）— キーワード一つでエージェント群をグラフ実行するOpenCode系ハーネス"
url: "https://github.com/code-yeongyu/oh-my-openagent"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["oh-my-openagent", "OmO", "OpenCode", "マルチエージェント", "ultrawork", "メモリ", "マルチモデル", "Stars約7.2万"]
source: "auto"
source_name: "GitHub / code-yeongyu"
added_date: "2026-12-25"
space_id: 244
---

# code-yeongyu/oh-my-openagent（OmO）— キーワード一つでエージェント群をグラフ実行するOpenCode系ハーネス

## 概要

OpenCode 系のマルチエージェント編成レイヤー oh-my-opencode の後継にあたる OmO（Stars約7.2万、Forks約5,900、2026-12-25時点、Releases 464）。現在は senpi（pi のフォーク）を土台にした単一コマンド omo として提供され、プロンプトに ultrawork（ulw）と書くだけで「コードベースを先に読み、計画し、各段階を証明してから次へ進み、実画面で結果を確認して完了まで進む」実行様式が有効になる。mass ulw では仕事全体がエージェントのグラフになり、部位ごとに合うモデルを並列に走らせ、完了と呼ぶ前に検証する。メモリは Markdown ファイルの Git リポジトリに置き、安価な伴走モデル（Kibitzer）が過去の作業を読んで本隊エージェントの同じ失敗を事前に止める。Claude／ChatGPT／Kimi／GLM のサブスクリプションを横断してモデルを混成でき、モデルごとに調整済みシステムプロンプトが付く。oh-my-claudecode（Claude Code版）と同じ系譜で、ハーネスを乗り換えても編成の考え方を持ち運ぶ事例。

## 要点

- ultrawork: キーワードで自律実行様式を切り替える設計。mass ulw ではタスクがエージェントのグラフ（DAG）になり、部位ごとにモデルを選んで並列実行し、検証を通してから完了とする
- Kibitzer メモリ: 作業記録を Markdown の Git リポジトリに保持し、安価な伴走モデルが過去の失敗を読んで本隊に助言する。「同じ説明を繰り返させない」ための仕組み
- モデル混成が前提: Claude、ChatGPT、Kimi、GLM 等のサブスクリプションに /login で接続し、タスクカテゴリごとにモデルと順序を設定できる。omo doctor で各カテゴリが実行可能かと担当モデルを確認できる
- 細部の作り込み: 独立したツール呼び出しを1プログラムに束ねて往復を減らす、不正なツール引数は実行前に修復する、ビルドやデプロイ待ちはポーリングでなく購読にする、長時間作業は確認記録を残して再開可能にする
- 旧 OpenCode 版や LazyCodex からの移行は omo setup がプロバイダ鍵・MCP・スキル・モデル選択を引き継ぐ

## リファレンス

- [リポジトリ（code-yeongyu/oh-my-openagent）](https://github.com/code-yeongyu/oh-my-openagent)
- [公式ドキュメント（omo.dev）](https://omo.dev)
- [姉妹編成レイヤー: Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)

## 元情報

- https://github.com/code-yeongyu/oh-my-openagent
