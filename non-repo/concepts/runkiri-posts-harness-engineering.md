---
title: "Harness engineering: everything around the model"
url: "https://runkiri.com/blog/posts/harness-engineering/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "ガードレール", "コードレビュー", "Lint"]
source: "auto"
source_name: "runkiri.com"
added_date: "2026-12-18"
space_id: 196
---

# Harness engineering: everything around the model

## 概要

コーディングエージェントはモデル単体ではなく、モデルとハーネスの組み合わせであるという視点から、ハーネスの定義と設計思想を整理した解説である。指示、ツール、セッションを跨ぐメモリ、テストやリンタ、サンドボックス、ログに加え、リポジトリやCI、可観測性、人によるレビューまでを意図的に設計することをハーネスエンジニアリングと位置づける。OpenAIやAnthropicなど複数チームの公開事例を横断し、短いマップ、ディスクへの状態保存、機械的チェック、主観的評価の分離といった共通パターンを抽出している。

## 要点

- Agent = Model + Harness という定義を提示する。ループで読み・ツール呼び出し・結果確認・次手を決めるのがモデルで、読み込む指示、呼べるツール、セッション間のメモリ用ファイル、誤りを伝えるテストやリンタ、被害を抑えるサンドボックス、経過を見るログがハーネスに当たる
- Mitchell Hashimotoが2026年2月に名付けた中心習慣は、エージェントがミスするたびに同じミスを再発できないよう環境側を変え、正しくできたか自己確認する手段を与えること。Ghosttyのインスペクタ向けAGENTS.mdの各行も、過去にエージェントが誤った事象に由来するという
- Zhong and Zhuの2026年5月のarXiv論文はハーネスの仕事を11項目に整理する：タスク仕様、コンテキスト選択、ツールアクセス、プロジェクトメモリ、タスク状態、可観測性、失敗帰属、検証、権限、エントロピー監査、介入記録
- ThoughtworksのBirgitta Böckelerによるmartinfowler.comの枠組みでは、行動前にエージェントを導くguidesと、行動後に監視して自己修正させるsensorsに分ける。ハーネスはコンテキストウィンドウ内だけでなく、リポジトリ、ツール、CI、可観測性、人によるレビュープロセスまで含む
- OpenAIの事例では手書きコードなしで約5か月・約100万行・約1,500件のマージ済みPRを出荷した。AGENTS.mdは約100行の目次に抑えて構造化したdocs/を正本とし、types→config→repo→service→runtime→UIという層状アーキテクチャは依頼ではなく機械的ルールと構造テストで強制した。エージェント自身がアプリを起動しUIを操作してログ・メトリクス・トレースを読めるようにした
- Anthropicの事例や他事例との共通点として、長時間タスクは記憶のない交代勤務のようにセッションを分け、初期化セッションがinit.sh、進捗ファイル、全件failとした200超の機能のJSONリストなどをディスクに残す。短いマップ、状態のディスク保存、可能な限りの機械的チェック、主観的判断への別途の判定者というパターンが事例横断で一致する

## リファレンス

- [Harness engineering: everything around the model - Kiri Blog](https://runkiri.com/blog/posts/harness-engineering/)

## 元情報

- https://runkiri.com/blog/posts/harness-engineering/
