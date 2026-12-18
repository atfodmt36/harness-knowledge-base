---
title: "alibaba/open-code-review — 決定論的パイプライン×LLMエージェントのハイブリッド・コードレビュー"
url: "https://github.com/alibaba/open-code-review"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["コードレビュー", "ガードレール", "Alibaba", "決定論的パイプライン", "Agent Skills", "CI/CD", "Stars約5.6万"]
source: "user"
source_name: "GitHub / Alibaba"
added_date: "2026-11-26"
space_id: 55
---

# alibaba/open-code-review — 決定論的パイプライン×LLMエージェントのハイブリッド・コードレビュー

## 概要

Alibaba社内の公式AIコードレビュー基盤をオープンソース化したCLIツール（Stars約5.6万、2026-11-26時点、Apache-2.0）。汎用エージェントにレビューを丸投げすると対象ファイルの取りこぼし、指摘位置のずれ、品質のばらつきが起きるという問題に対し、ファイル選定・束ね・ルール照合・位置付けといった間違えてはいけない工程を決定論的な工学処理で固め、LLMは動的な文脈取得と判断に集中させるハイブリッド設計を取る。50リポジトリ・200PR・1,505件の正解付きベンチマークでは、同じモデルを使う汎用エージェント比で精度とF1が高く、トークンは約1/9とされる。Claude Code、Codex、Cursor等向けのAgent Skillsとしても導入でき、ネイティブ方式と、既存エージェントにレビュー手順とガードレールを渡す委任方式がある。

## 要点

- 核心は決定論×エージェントの分担: ファイル選定、関連ファイルの束ね（バンドル単位でサブエージェント化し文脈を分離）、テンプレートによる細粒度ルール照合、位置付け・内省モジュールを工学側で保証する
- 組み込みルールセットは多言語対応で、NPE、スレッド安全性、XSS、SQLインジェクション等を扱う。モデルはOpenAI互換・Anthropic互換のエンドポイントを設定できる
- 使い方: ocr review（差分レビュー）、ocr scan（差分のない全体監査）、GitHub Action（action.yml）でのCI組み込み。結果はJSON出力でき、後段の機械検証に渡せる
- ベンチマークは意図的なトレードオフも明記する: 再現率（Recall）は汎用エージェントより低く、誤報を減らす精度優先の設計である
- 導入は npm install -g @alibaba-group/open-code-review、または npx skills add alibaba/open-code-review でスキルとして。委任方式ならOCR側のモデル設定なしで既存エージェントの認証をそのまま使える

## リファレンス

- [リポジトリ（alibaba/open-code-review）](https://github.com/alibaba/open-code-review)
- [公式サイト・ドキュメント](https://open-codereview.ai)
- [紹介記事: Four Agent Harness Repos. Four Tech Giants. One Week.（dev.to）](https://dev.to/max_quimby/four-agent-harness-repos-four-tech-giants-one-week-1e8i)

## 元情報

- https://github.com/alibaba/open-code-review
