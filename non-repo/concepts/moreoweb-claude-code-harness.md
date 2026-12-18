---
title: "Claude Codeのハーネスとは？5つのファイルで、毎回同じ手順で作業を任せる方法 | moreo note"
url: "https://moreoweb.com/claude-code-harness/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ガードレール", "Hooks"]
source: "auto"
source_name: "moreoweb.com"
added_date: "2026-12-17"
space_id: 186
---

# Claude Codeのハーネスとは？5つのファイルで、毎回同じ手順で作業を任せる方法 | moreo note

## 概要

Claude Codeに毎回同じルールや手順を口頭で繰り返す負担を、ファイルとして周囲に配置するハーネスで減らす方法を初心者向けに解説した記事。公式ドキュメントの定義をかみ砕き、モデルが考える部分と、何を読ませ・使わせ・どこまで許すかを決める周囲の仕組みを区別する。練習用フォルダを例に5つのファイルの役割と作る順番を示し、まずはCLAUDE.mdとprogress.mdだけから始める段階的な導入を勧めている。

## 要点

- ハーネスはモデル自体ではなく、その周囲で何を読ませるか・何を使わせるか・どこまで許すかを決めるレイヤーであり、Claude Codeに最初からある基本形に自分用のルールや手順を追加して育てる
- 5つのファイルの役割分担：CLAUDE.mdは毎回守るルール、progress.mdは引き継ぎメモ、.claude/settings.jsonは触らせない場所の禁止設定、スキル（SKILL.md）は再利用する手順書、サブエージェントは作成者と別の目での確認係
- 最初から全部揃えずCLAUDE.mdとprogress.mdの2つから始める。CLAUDE.mdは短く保ち（公式目安は1ファイル200行以内）、冒頭でprogress.mdを読むことと終了前に書き直すことを指示すると新しい会話でも続きから始められる
- 書いて頼むことと設定で止めることを分けるのが要点で、公開中ファイルのような重要箇所は文章の注意書きではなくsettings.jsonでアクセスを止める
- スキルの追加目安は同じ説明を3回したとき。SKILL.mdのdescriptionにいつ使うかと実際に使う言葉を書くと呼ばれやすくなり、確実に使いたい場合は/article-checkのように名前で明示的に呼ぶ
- 進捗をファイルに残し1回に1つだけ進める考え方は、Anthropicの長時間エージェント向けハーネス論を最小化したもので、慣れたら保存直後に自動確認するhooksへ拡張できる

## リファレンス

- [Claude Codeのハーネスとは？5つのファイルで、毎回同じ手順で作業を任せる方法 | moreo note](https://moreoweb.com/claude-code-harness/)
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Claude Code公式ドキュメント：Claude Codeの仕組み](https://code.claude.com/docs/ja/how-claude-code-works)

## 元情報

- https://moreoweb.com/claude-code-harness/
