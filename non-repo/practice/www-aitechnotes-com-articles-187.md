---
title: "仕様駆動開発でAIエージェントを構築する第一歩 | AI Tech Notes"
url: "https://www.aitechnotes.com/articles/187.html"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "concept"
tags: ["仕様駆動開発", "AI駆動開発", "テスト駆動開発", "AIエージェント", "JSON Schema", "pytest"]
source: "auto"
source_name: "www.aitechnotes.com"
added_date: "2026-12-28"
space_id: 260
---

# 仕様駆動開発でAIエージェントを構築する第一歩 | AI Tech Notes

## 概要

仕様駆動開発（SDD）をAIエージェント開発に適用する入門記事で、実装に先立ってシステムの振る舞いを機械可読な形式仕様として定義する考え方を解説している。LLMの確率的で予測しにくい挙動に対し、仕様で入出力や意思決定、検証条件を固定することで予測可能性と保守性を高めることを狙う。具体的にはJSON Schemaによるツール定義、動作ルールの明文化、pydanticとpytestによる仕様準拠テストという3段階と、仕様作成から反復改善までのワークフローを示す。TDDは代替ではなく、仕様をテストで裏付ける補完手法として位置付けられている。

## 要点

- SDDは動作検証に焦点を当てるTDDと異なり、「システムが何をすべきか」を機械可読な形式仕様として先に定義し、その仕様で実装・検証・AIの挙動制御を行う
- ステップ1では仕様言語を選定し、最も一般的な例としてJSON Schemaでエージェントが呼び出せるツールの入出力を定義する
- ステップ2ではエージェントの意思決定を含む動作ルールを明文化し、LLMの確率的な振る舞いを仕様の範囲に収める
- ステップ3ではPythonのpydanticとpytestを使い、エージェントが仕様を守っているかを仕様ベースのテストで検証する
- 実践ワークフローは仕様ドラフト作成（1〜2日）、実装と仕様コードの統合（3〜5日）、テストと反復改善（2〜3日）の3フェーズで進める
- TDDはSDDの代替ではなく補完関係にあり、SDDで定めた仕様をTDDのテストで検証することで堅牢性を高める

## リファレンス

- [仕様駆動開発でAIエージェントを構築する第一歩 | AI Tech Notes](https://www.aitechnotes.com/articles/187.html)
- [JSON Schema 公式サイト](https://json-schema.org/)
- [Pydantic 公式ドキュメント](https://docs.pydantic.dev/)
- [pytest 公式ドキュメント](https://docs.pytest.org/)

## 元情報

- https://www.aitechnotes.com/articles/187.html
