---
title: "buildermethods/agent-os — コードベース規約を抽出・注入して仕様駆動開発の質を上げる仕組み"
url: "https://github.com/buildermethods/agent-os"
category: "実践・構築"
category_slug: "practice"
frame: "repositories"
kind: "repo"
tags: ["仕様駆動開発", "ハーネス", "規約注入", "Claude Code", "Cursor", "Stars約0.6万"]
source: "user"
source_name: "GitHub / Builder Methods"
added_date: "2026-12-17"
space_id: 189
---

# buildermethods/agent-os — コードベース規約を抽出・注入して仕様駆動開発の質を上げる仕組み

## 概要

コードベースの規約やパターンを抽出して文書化し、作るものに応じて関連する規約だけをエージェントへ注入することで、仕様駆動開発の仕様と実装の質を上げるシステム（Stars約5,697、2026-12-17時点、MIT）。Claude Code、Cursor、Antigravity等と併用でき、言語やフレームワークを問わない。規約の発見（Discover）、注入（Deploy）、仕様の整形（Shape Spec）、規約の索引化（Index）という4つの中核機能で、エージェントが「自分の流儀で作る」状態を保つ。

## 要点

- Discover Standards: コードベースからパターンと規約を抽出して文書化された standards にする
- Deploy Standards: 何を作るかに応じて関連規約だけを賢く注入し、文脈の肥大を避ける
- Shape Spec: より良い計画を作るための仕様整形を支援し、仕様の質が実装の質を決めるという前提に立つ
- Index Standards: 規約を整理し発見可能に保つことで、長期運用でも規約側が腐らないようにする

## リファレンス

- [リポジトリ（buildermethods/agent-os）](https://github.com/buildermethods/agent-os)

## 元情報

- https://github.com/buildermethods/agent-os
