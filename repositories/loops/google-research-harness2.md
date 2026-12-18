---
title: "google-research/harness2 — モデルの重みを固定したままハーネス自体を再帰的に改善するフレームワーク"
url: "https://github.com/google-research/harness2"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["harness2", "Google Research", "自己改善ループ", "ハーネスエンジニアリング", "Propose-Probe-Compose", "Codex", "OpenCode", "Stars約2.6万"]
source: "user"
source_name: "GitHub / Google Research"
added_date: "2026-11-30"
space_id: 80
---

# google-research/harness2 — モデルの重みを固定したままハーネス自体を再帰的に改善するフレームワーク

## 概要

Google Cloud AI Research と Northwestern University による、エージェントのハーネス自体を自動で改善する研究フレームワーク（Stars約2.6万＝25,740、2026-11-30時点、Apache-2.0、2026-10-06公開）。モデルの重みは固定し、編集対象はハーネスの8部品（システムプロンプト、ガードレール、メモリ、ツールガイダンス、サブエージェント、スキル、スクリプト、プラグイン）。タスクごとに Propose–Probe–Compose で現タスク向けにハーネスを磨く「タスクレベル再帰」と、採用したハーネスと根拠のある教訓を蓄積して次の改善を導く「ハーネスレベル再帰」の2層で自己改善する。論文（arXiv:2610.14224）では1ステップで GLM-5 と Gemini 3.5 Flash がベースハーネス比で最大+11.5点（WorkBuddy-Bench）、+4.5点（JobBench）、LAB の partial pass rate +11.8ポイントを記録。研究リリースであり、Google の公式サポート対象外と明記されている。

## 要点

- 編集可能なハーネス部品は8つ: システムプロンプト、ガードレール、メモリ、スキルが文脈構築、ツールガイダンスとスクリプトがツール界面、サブエージェントが委任、プラグインがミドルウェアを担う
- タスクレベル再帰は Propose–Probe–Compose: 候補ハーネス（汎用改善とドメイン特化の2種）を同じタスクで実行し、行動の対照から正解フィードバックなしに改良版を合成する
- 並列再帰（広く探す）と逐次再帰（深く磨く）の2モードがあり、予算は --k で調整。実行器は OpenCode が既定、Codex にも切替可能（--substrate cx）
- ハーネスレベル再帰がタスクをまたぐ記憶になる: 採用ハーネスと教訓（experience）を保持し、次タスクの提案を導く。NTT実践事例や starter-kit の『訂正ループ』と同型の発想を、ベンチマークで測れる形にした研究版
- 注意点もREADMEが明記: 実行器のネットワークアクセスは無制限で Codex はサンドボックス無効で動くため、評価前にベンチマークの答えへのアクセスを遮断する設定が要る。モデル実行には追加コストがかかる
- 導入は Linux + Python 3.12 + uv。モデル不要のローカルデモ（harness2-demo）があり、決定的な編集器で両再帰モードを試せる

## リファレンス

- [リポジトリ（google-research/harness2）](https://github.com/google-research/harness2)
- [論文 Harness²: Recursive Agent Harnessing for an Open World（arXiv:2610.14224）](https://arxiv.org/abs/2610.14224)
- [プロジェクトサイト](https://harness2.github.io)

## 元情報

- https://github.com/google-research/harness2
