---
title: "Claude Codeとは何か — 概念・誕生の背景・全体像 | Claude Code完全解説書 第1章 | 株式会社homula"
url: "https://www.homula.jp/learn/guides/claude-code/what-is-claude-code"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Claude Code", "エージェント"]
source: "auto"
source_name: "www.homula.jp"
added_date: "2026-12-06"
space_id: 116
---

# Claude Codeとは何か — 概念・誕生の背景・全体像 | Claude Code完全解説書 第1章 | 株式会社homula

## 概要

Claude Codeを、補完型・チャット型に続く第3世代のエージェント型コーディングツールとして位置づけ、その正体を公式ドキュメントの言うagentic harnessとして解説する入門章である。LLM単体はテキスト応答しかできないが、ハーネスがツール・コンテキスト管理・実行環境を与えることで、ファイル編集やテスト実行、再修正まで自律的に行えるようになるという構図を示す。UIで包装せず薄いラッパーでモデルの能力を届ける設計思想や、利用環境が変わっても核は同一である点、ターミナルネイティブゆえのパイプラインやCI/CDとの組み合わせやすさも整理する。

## 要点

- 第3世代のエージェント型ツールとして位置づけられる：タスクを渡すとファイル編集・コマンド実行・テスト確認・自己修正まで自律的に行い、開発者は「何をしたいか」を伝え、「どうやるか」はAIが判断する
- 公式ドキュメントの定義ではClaude Codeはagentic harnessであり、ツール・コンテキスト管理・実行環境を提供して言語モデルを有能なコーディングエージェントに変える外殻である。LLM単体はテキスト応答のみだが、ツールを持つことで行動できる
- 設計思想は薄いラッパー：多くのツールがUIやワークフローでモデルを包装するのに対し、可能な限り薄い層でモデルの能力をそのまま開発者に届けることを目指す
- 利用環境が複数あっても核であるエージェンティックループ・ツール・能力は同一で、変わるのはコードの実行場所と操作方法だけである
- Cursorとの違いはターミナルネイティブである点にあり、Unix哲学に基づくcomposability、すなわちパイプライン連携やCI/CD統合が差別化ポイントとされる

## リファレンス

- [Claude Codeとは何か — 概念・誕生の背景・全体像 | 株式会社homula](https://www.homula.jp/learn/guides/claude-code/what-is-claude-code)
- [Claude Code公式ドキュメント「How Claude Code works」](https://code.claude.com/docs/en/how-claude-code-works)

## 元情報

- https://www.homula.jp/learn/guides/claude-code/what-is-claude-code
