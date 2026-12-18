---
title: "【実践事例・公開リポジトリなし】自分の代わりに動くAgentへ。Claude CodeとCodexで作る自律改善ハーネス"
url: "https://zenn.dev/nttdata_tech/articles/9562962cc181a1"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["実践事例", "個人ハーネス", "_harness", "AGENTS.md", "hooks", "harness-doctor", "skill-mining", "Loop Engineering", "Claude Code", "Codex"]
source: "user"
source_name: "Zenn / nttdata_tech"
added_date: "2026-11-25"
space_id: 2
---

# 【実践事例・公開リポジトリなし】自分の代わりに動くAgentへ。Claude CodeとCodexで作る自律改善ハーネス

## 概要

2026年7月から約4か月、開発・調査・資料作成・チャット確認までを Claude Code と Codex に任せて運用した個人ハーネスの設計を、実ファイル付きで公開した記事。核心は「プロンプトを磨くより構造を作る」こと。規約・台帳・文脈・記録・検査の5責務を _harness という単一Gitリポジトリに集め、フォルダと概念の置き場を決めて Agent が自分で読み・書き・検査できる形にした。316タスク・1,329セッションがこの上で回り、個人の工夫をチームの設計リポジトリにも移植できたとしている。公開リポジトリはないため、この知識ベースではリポジトリではなく実践事例として分離して収録する。

## 要点

- 5責務分離: 規約=AGENTS.master.md（どう働くか）、台帳=registry/（どこに何があるか）、文脈=context/（私と状況の理解）、記録=journal/（何をなぜ）、検査=harness-doctor
- コンテキスト層が最も効いた: PROFILE.md と INDEX.md は各3,000字以内に抑え常時読む。訂正は種類で行き先が決まる（共通の好み→PROFILE、業務作法→styles/、現況→projects/、技術の罠→knowledge/、働き方→規約）ため、Agentが自分で振り分けて次セッションに渡せる
- hooksで守る線を限定: SessionStart=文脈復元（止めない）、Stop=記録不足なら1回だけ止めて『何をすれば終われるか』を返す、SessionEnd=会話原本の場所を台帳に自動記録（止めない）。常駐プロセスは置かず、周期処理は SessionStart 時に期限切れなら起動
- チーム実行: まとめ役が仕事の中身で役割（explorer/researcher/drafter/reviewer/triager/critic）とモデルを選んで編成し、状態は共有ボード board.jsonl/BOARD.md に集約。人に戻すのは破壊的操作・外部送信・範囲変更・価値判断の4条件だけ
- 異常は防ぐより検知: harness-doctor は週1回、報告のみで直さない。検査項目は過去の実害の一覧（BOMなし文字化け、制御文字混入、INDEX不整合、鮮度低下など）。検査しないものも明記する
- 5つのループ（Loop Engineering）: Agentループ（秒・分）→完遂ループ→セッションループ→訂正ループ→週次改善ループ（skill-mining / harness-review）。大事なのは『1回の終わりを何で決めるか』を各ループで明確にすること
- 始めるなら3つだけ: (1)規約の正本1枚＋薄い入口、(2)タスクフォルダ＋TASK.md/log.md＋原本の場所、(3)上限つきPROFILE.mdへの訂正の置き場

## リファレンス

- [原典（Zenn記事）](https://zenn.dev/nttdata_tech/articles/9562962cc181a1)
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/)
- [Anthropic: 長時間実行Agentのハーネス設計](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Anthropic: コンテキストエンジニアリング](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)

## 元情報

- https://zenn.dev/nttdata_tech/articles/9562962cc181a1
