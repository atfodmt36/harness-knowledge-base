---
title: "cloudflare/security-audit-skill — 独立検証つき6フェーズで回すセキュリティ監査スキル"
url: "https://github.com/cloudflare/security-audit-skill"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["Cloudflare公式", "security-audit", "スキル", "セキュリティ監査", "敵対的検証", "ガードレール", "カバレッジ台帳", "Stars約8万"]
source: "user"
source_name: "GitHub / Cloudflare 公式"
added_date: "2026-11-30"
space_id: 81
---

# cloudflare/security-audit-skill — 独立検証つき6フェーズで回すセキュリティ監査スキル

## 概要

Cloudflare のセキュリティAI研究チームが公開した、コーディングエージェントを構造化されたセキュリティ監査人に変えるスキル（Stars約8万＝80,110、2026-11-30時点、MIT、2026-06-18公開）。Cloudflare 社内のフリート規模の脆弱性発見ハーネスの種（seed）になった単一リポジトリ版で、そのプロンプト群は社内システムにほぼそのまま残っているという。監査は6フェーズ（偵察→カバレッジ主導の探索→候補の検証→構造化出力→記録の独立検証→中立な報告）で進み、発見は「見つけたエージェントとは別の新規エージェントが反証を試みる」敵対的検証を通ったものだけが confirmed になる。成果物は coverage-ledger.json と findings.json という機械可読な台帳で、依存ゼロの Node バリデータがスキーマ検証する。

## 要点

- 6フェーズ: (1)偵察でアーキテクチャ・信頼境界・入力面を architecture.md と coverage-ledger.json に記録、(2)台帳の単位ごとに隔離したハンターを割り当てカバレッジ批評役が穴を探す、(3)候補ごとに新規の検証役が反証を試みる、(4)confirmed/needs_validation/rejected の3判定を findings.json に構造化、(5)最終記録をさらに独立検証、(6)検証済み記録から報告書を生成
- 設計原則が検証系ハーネスの見本になる: 確立した境界違反だけを confirmed にする／深刻度はチェックリスト逸脱ではなく likelihood×impact で決める／多層防御の欠けは脆弱性ではなく hardening note に留める
- 対象コードを実行する場合は OS強制サンドボックス（外部ネットワーク無効、環境の無害化、リソース制限、書き込みはスクラッチのみ）が必須要件で、満たせなければ実行せず needs_validation に留める安全側の設計
- 攻撃クラス別の探索ガイドを同梱: Web/認証、メモリ安全、AI/LLM（プロンプトインジェクション等）、サプライチェーン/CI、クラウド、デスクトップ/モバイル・ローカルIPC など
- 複数回の実行は加算的: 過去の台帳と findings を使って未カバー箇所を狙い直す。社内テストでは1回の実行で見つかるのは、繰り返し実行で見つかる脆弱性全体のおよそ半分だったとされる
- 導入は npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit（--global でユーザー単位）。並列サブエージェントを使えるエージェントと Node.js が必要

## リファレンス

- [リポジトリ（cloudflare/security-audit-skill）](https://github.com/cloudflare/security-audit-skill)
- [解説: Cloudflare's Security Audit Skill for Coding Agents（AgentBeam）](https://www.agentbeam.com/blog/cloudflare-security-audit-skill-coding-agents)

## 元情報

- https://github.com/cloudflare/security-audit-skill
