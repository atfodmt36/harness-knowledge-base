---
title: "ハーネスエンジニアリングの現在地｜記事と OSS 11件を比較 | フナイログ"
url: "https://www.funailog.com/blog/2026/harness-engineering-landscape/"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネスエンジニアリング", "ハーネス", "AI駆動開発", "ガードレール", "Hooks", "PreToolUse"]
source: "auto"
source_name: "www.funailog.com"
added_date: "2026-12-27"
space_id: 253
---

# ハーネスエンジニアリングの現在地｜記事と OSS 11件を比較 | フナイログ

## 概要

ハーネスエンジニアリングに関する記事とOSS計11件を読み比べ、共通点と立場の違いを整理した概観記事。作り手側の内部ハーネスと、CLAUDE.mdやフックなど使い手側の外部ハーネスを区別した上で、後者を中心に論じる。多くの資料に共通する5パターンを抽出するとともに、権限・安全の具体策や、モデル改善に応じてハーネスを削るべきだという視点など、解釈が分かれる論点も対比する。著者自身の.claude/rules/での半年ほどの運用やsuperpowersからの取り込みにも触れている。

## 要点

- 内部ハーネス（LangChainやAnthropicが語る作り手側の設計）と外部ハーネス（CLAUDE.mdやフックで使い手が行動をガイドする設計）を区別しないと議論が噛み合わない。本記事の主対象は外部ハーネス
- 11件に共通する5パターンはエージェントループ、生成と評価の分離、ファイルによる知識、権限と安全モデル、コンテキスト管理であり、現行モデルでは基礎的制約として位置づけられる
- 権限・安全ではgit push --forceやrm -rf等の遮断に加え、pre-commit回避の--no-verifyをフックで止めるとエージェントがLint設定を緩める抜け道を探すため、PreToolUseで.eslintrc／biome.json／pyproject.toml／tsconfig.json等の編集自体をブロックする実装が紹介される
- OpenHarnessは権限設計が最も精緻な例として、Default／Auto／Plan Modeの3段階、パスルール、コマンドdenyリストを持つとされる
- nogatakaのエスカレーションラダーは、ルール違反が3回起きたら強度を1段階上げる運用で、最初から全てフックでブロックして速度を落とさず、文書だけに頼らず段階的に締める考え方
- Anthropicの視点ではハーネスの各要素はモデル限界への仮説をエンコードしたものであり、何を防ぐのか・前提はまだ成り立つかを問い直し、モデル改善時には削る判断も含めて仮説を管理することが本質とされる

## リファレンス

- [ハーネスエンジニアリングの現在地｜記事と OSS 11件を比較 | フナイログ](https://www.funailog.com/blog/2026/harness-engineering-landscape/)

## 元情報

- https://www.funailog.com/blog/2026/harness-engineering-landscape/
