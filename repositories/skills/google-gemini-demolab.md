---
title: "google-gemini/demolab — Geminiチーム自身のエージェントスキル集（ブラインド評価つき）"
url: "https://github.com/google-gemini/demolab"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Agent Skills", "Gemini", "公式", "評価", "リサーチ", "フロントエンド", "Stars約1.2万"]
source: "auto"
source_name: "GitHub / Google Gemini"
added_date: "2026-12-30"
space_id: 280
---

# google-gemini/demolab — Geminiチーム自身のエージェントスキル集（ブラインド評価つき）

## 概要

Geminiチームが実際に使って検証したクリエイティブ／フロントエンド／実験系のエージェントスキルを公開するライブラリ（Stars約1.2万、Forks約740、2026-12-30時点、Apache-2.0）。スキルは、プロンプトを肥大化させずに再利用可能な技法・デザイン指針・ワークフローを必要なときに渡す軽量な仕組みとして位置づけられる。収録スキルは、並行サブエージェントで一次情報の検証と引用つきレポート合成を行う deep-research、Webインターフェースの設計・構築を行う gemini-frontend-design、視差スクロールサイトをPlaywrightのピクセル対比QAまで含めて作る nano-banana-parallax、検証済みエビデンスを図表化する research-visuals の4つ。deep-researchはGemini 4モデルで数百件のブラインド評価を行い、スキルなしベースラインに対する審査員の選好結果を公開している。公式チームのスキルは「作って公開」だけでなく効果測定まで含む点が参考になる。

## 要点

- deep-research: 並行サブエージェントが独立に検索・一次情報検証・引用つき合成を行う。数百件のブラインド評価でスキルなしベースラインとの比較結果を公開
- nano-banana-parallax は生成からPlaywrightによるピクセル対比QAまでを1スキルに含み、検証込みのスキル設計になっている
- スキルを「毎回のプロンプトを太らせず、必要なときに技法と指針を渡す軽量な仕組み」と定義し、Agent Skillsフォーマットに準拠
- Googleのモデルチーム自身の運用スキルをそのまま公開する形態で、google/skills（製品向け）とは役割が異なる

## リファレンス

- [リポジトリ（google-gemini/demolab）](https://github.com/google-gemini/demolab)
- [Agent Skills 公式サイト](https://agentskills.io/)

## 元情報

- https://github.com/google-gemini/demolab
