---
title: "GoogleChrome/modern-web-guidance — エージェントを最新のWeb標準へ寄せる公式スキル集"
url: "https://github.com/GoogleChrome/modern-web-guidance"
category: "スキル・プレイブック"
category_slug: "skills"
frame: "repositories"
kind: "repo"
tags: ["Modern Web Guidance", "Google公式", "Web", "Agent Skills", "Baseline", "AI Slop対策", "Chrome DevTools", "Stars約2.7万"]
source: "user"
source_name: "GitHub / Google Chrome（Microsoft Edge、Mozilla Firefox、MDNと共同）"
added_date: "2026-11-27"
space_id: 62
---

# GoogleChrome/modern-web-guidance — エージェントを最新のWeb標準へ寄せる公式スキル集

## 概要

Google Chromeチームが中心となりMicrosoft Edge、Mozilla Firefox、MDNが共同で維持する、コーディングエージェント向けのWebプラットフォーム専門スキル集（Stars約2.7万、2026-11-27時点、Apache-2.0、ガイド本文はCC BY 4.0）。エージェントが学習データの古いパターンに寄って冗長なJavaScriptや旧来の実装を出す問題に対し、269のモダンWeb機能について専門家が検証した実装ガイドとブラウザ互換データを、ローカル検索で必要な分だけ文脈へ返す。Google内部ベンチではベストプラクティス遵守が約37ポイント改善したとされる。プラットフォーム公式のエージェント向け資産という観点で、android/skillsと並ぶWeb側の原典。

## 要点

- 狙いはAI Slopの一種である「古いWebパターンの生成」への対策: 学習データに多いレガシーコードへ寄る癖を、検索可能な最新ガイドで上書きする
- ガイドはトークン効率を重視して編集され、モデルが既に知っている低水準の内容はevalsで剪定する。効果測定のダッシュボードも公開している
- プロジェクト設定 .mwgrc や CLAUDE.md/AGENTS.md への Baseline 目標の明記と組み合わせ、対応ブラウザ範囲に沿ったフォールバックを選ばせる
- 導入経路がハーネスごとに用意されている: 専用CLIの対話ウィザード、npx skills、Claude Code/Codex/Copilot等のプラグインマーケットプレイス、Gemini拡張など
- Chrome DevTools for agents と組み合わせると、ガイドで生成→実ブラウザで検証という生成と検証のループが閉じる

## リファレンス

- [リポジトリ（GoogleChrome/modern-web-guidance）](https://github.com/GoogleChrome/modern-web-guidance)
- [公式ドキュメント（Chrome for Developers）](https://developer.chrome.com/docs/modern-web-guidance)
- [大手4社のハーネス系リポジトリ動向（dev.to）](https://dev.to/max_quimby/four-agent-harness-repos-four-tech-giants-one-week-1e8i)

## 元情報

- https://github.com/GoogleChrome/modern-web-guidance
