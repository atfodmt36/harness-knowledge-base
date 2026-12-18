---
title: "SylphAI-Inc/atskills — インストールせずパスで使う @skills プロトコルと参照実装"
url: "https://github.com/SylphAI-Inc/atskills"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Agent Skills", "@skills", "プロトコル", "SKILL.md", "コンテキスト管理", "AdaL", "Stars 87"]
source: "user"
source_name: "GitHub / SylphAI（論文は UT Austin と共著）"
added_date: "2026-12-02"
space_id: 93
---

# SylphAI-Inc/atskills — インストールせずパスで使う @skills プロトコルと参照実装

## 概要

Agent Skills の取得・利用のライフサイクルを変えるオープンプロトコル @skills の仕様と参照実装（Stars 87、2026-12-02時点、MIT。規模は小さいが、スキル形式そのものへの提案として原典性があるため収録）。従来のスキル利用は「インストール」が前提で、入れたスキルの説明文が常時プロンプトに残り枠を奪い、名前による同定では同名スキルの衝突も起きる。本プロトコルはパスをスキルの住所とし、「読むこと自体が使うこと」として、インストールなし・常駐コストなしでスキルやコレクションをオンデマンドに使う。背景には公開スキル56,804件・1,133リポジトリを数えた2026年7月のエコシステム調査（arXivプレプリント「@skills: Attention Is All You Have」）がある。

## 要点

- 3つの層を使い分けでコストを調整する: Use（@skills:<path> で今回だけ読む）、Save（:save で .atskills/ にベンダーコピーを保存し出典 .source を記録）、Auto-trigger（:install で .atskills/.autotrigger に1行追加。.gitignore と同じ意味論で否定指定も可）
- パスが同一性: gh:owner/repo/path のように GitHub のパスで一意に指すため、同名スキルの取り違えが起きない。ディレクトリ自体がメニュー（一覧の各行がそのまま有効な住所）になり、1スキル・コレクション・リポジトリ全体を同じ操作で扱える
- コレクション上限は1参照あたり128スキル。超過時はダウンロード前に拒否し、より小さいパスの候補を返す（blobなしの部分取得で数えるため無駄な転送がない）
- 参照実装は TypeScript のプロトコルコア＋CLI（依存は ignore のみ）で、単体テストと実リポジトリ・PTY駆動のE2Eチェックを含む。AdaL CLI で本番利用されているとされる
- 既存のインストール型スキルとは形式が同一で双方向に互換: インストール済みスキルも GitHub パスで参照でき、本プロトコルのスキルもコピーすれば通常のスキルとして使える

## リファレンス

- [リポジトリ（SylphAI-Inc/atskills）](https://github.com/SylphAI-Inc/atskills)
- [スキルハブ atskills.one（検索・ランキング用、利用自体には不要）](https://atskills.one)

## 元情報

- https://github.com/SylphAI-Inc/atskills
