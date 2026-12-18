---
title: "@mccune1224/pi-pstack · Packages · Pi"
url: "https://pi.dev/packages/@mccune1224/pi-pstack?name=PI%3D&page=102"
category: "ツール・製品"
category_slug: "tools"
frame: "non-repo"
kind: "service"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "ガードレール", "Pi", "スキル"]
source: "auto"
source_name: "pi.dev"
added_date: "2026-11-30"
space_id: 79
---

# @mccune1224/pi-pstack · Packages · Pi

## 概要

Pi Agent Harness向けに、Lauren TanのCursor用pstack、すなわちPotetoのエンジニアリングワークフローを移植したパッケージの紹介ページ。50のスキルと2つのエージェントに加え、スキルファイルだけでは触れない設定・セッション・コンパクション・コンテキストウィンドウへ介入する拡張を持つ点が特徴とされる。コンテキストガード、実行状態を保持するコンパクション、モデル割り当てのセットアップと設定検証により、厳密なプレイブック運用をハーネス側で支える。

## 要点

- 50スキル・2エージェントと拡張で構成され、/poteto-modeで23のプレイブックから1つを照合し、その手順をToDoへ逐語的に展開する粘着モードを提供する
- セットアップウィザード/pstack-setupは推論予算（unlimited、large、medium、small）を聞き、セッションで到達可能なモデルへ6つの役割を割り当てる。デフォルトはinheritで、委任先エージェントが親モデルを継承する
- コンテキストガードはPoteto Mode時に毎ターン使用率を計測し、70%で長い出力をファイルへ逃がす、85%で決定状態を保存する、92%でワンキーコンパクションを提示し、エディタ下のHUDに計測値を常時表示する
- コンパクション時の要約は、照合したプレイブックと現在のステップ、原則を引用した決定台帳、検証した内容と方法、ファイルパス、次アクションを保持するよう整形される
- /pstack-doctorは両設定ファイルの検証、黙って無効になる役割名のタイポ、パッケージ内エージェントのfrontmatter、取り込んだプレイブック数、不足するcompanionパッケージ、上流ピンを報告する
- 上流Cursor版からの適応はscripts/pi-deltas.jsonにデータとして宣言され移植差分を検証可能にする。利用にはPi 0.84以上と、subagentツールを登録するpi-subagentsが必要で、欠如時は起動時に警告する

## リファレンス

- [@mccune1224/pi-pstack · Packages · Pi](https://pi.dev/packages/@mccune1224/pi-pstack?name=PI%3D&page=102)
- [McCune1224/pi-pstack (GitHub)](https://github.com/McCune1224/pi-pstack)

## 元情報

- https://pi.dev/packages/@mccune1224/pi-pstack?name=PI%3D&page=102
