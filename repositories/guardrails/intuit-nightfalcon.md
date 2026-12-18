---
title: "intuit/NightFalcon — IntuitとOpenAIが公開した9フェーズのセキュリティレビュー・ハーネス"
url: "https://github.com/intuit/NightFalcon"
category: "検証・ガードレール"
category_slug: "guardrails"
frame: "repositories"
kind: "repo"
tags: ["NightFalcon", "Intuit", "OpenAI", "セキュリティレビュー", "コードレビュー", "ガードレール", "SARIF", "Stars約18"]
source: "user"
source_name: "GitHub / Intuit（OpenAIと共同開発）"
added_date: "2026-12-06"
space_id: 120
---

# intuit/NightFalcon — IntuitとOpenAIが公開した9フェーズのセキュリティレビュー・ハーネス

## 概要

IntuitのサイバーセキュリティチームがOpenAIのエージェント設計支援を受けて作り、自社で使ってきたセキュリティレビュー・ハーネスを2026年12月3日にオープンソース化したもの（Apache-2.0、Stars約18、2026-12-06時点・公開直後）。Claude Code、Codex、Cursorのいずれでも同じ9フェーズのワークフローを強制実行し、サービス横断のデータフローと認可関係を地図化して、認可の抜け・過剰な権限・認証欠如といったビジネスロジック系の脆弱性を探す。高深刻度の候補は盲検の Devil's Advocate エージェントが反論・棄却し、PoC作成とその盲検レビューまで行い、結果はMarkdown／JSON／SARIFと横断エグゼクティブレポートで出す。Intuitの公表では、クローズした指摘の87%が実在の脆弱性として確認・修正された。単独実行は完全なセキュリティ評価ではないこと、誤検知や見逃しがあり得ることも公式に明記されている。

## 要点

- 9フェーズ: 初期化とクローン（対象リポジトリの正確なバージョンを記録、取得失敗なら停止）→範囲と棚卸し→データフロー追跡→発見とP0-P4スコアリング→盲検Devil's Advocateによる敵対的討論→公開アドバイザリでの検証→PoC生成と2名の盲検レビュー→リポジトリ別レポート→横断エグゼクティブレポート
- 従来スキャナが苦手なサービス横断の認可・業務ロジックを主対象にする。Intuit内の内訳は認可の抜けが約3割、過剰な権限が約2割、認証欠如が約7件に1件
- 組織のポリシー・認可ルール・アプリケーション文脈を NIGHTFALCON_CONTEXT_ROOT 経由で渡せる。文脈なしでも実行可能
- 再現性の仕掛け: receipt JSONが解析したコミットSHA、プラグインバージョン、参照した全ソースファイルのSHA-256を束ね、後から指摘がまだ当てはまるか確認できる
- 導入はクライアント別: Claude CodeとCodexはプラグイン（Codexは agent の max_depth 5以上が必要）、Cursorはプロジェクト単位でファイルを配置する

## リファレンス

- [リポジトリ（intuit/NightFalcon）](https://github.com/intuit/NightFalcon)
- [報道: Intuit and OpenAI open-sourced the agent harness Intuit uses to audit its own code（Sanctity AI）](https://www.sanctity.ai/signal/intuit-nightfalcon-open-source-e131)
- [報道: NightFalcon: open-source AI security review from Intuit（AI Scoop）](https://aiscoopnews.com/posts/intuit-openai-nightfalcon-security-review/)

## 元情報

- https://github.com/intuit/NightFalcon
