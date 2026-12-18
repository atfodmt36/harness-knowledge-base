---
title: "kurone-kito/idd-skill — Issue駆動でIssueが閉じるまで回し続けるループエンジニアリング・キット"
url: "https://github.com/kurone-kito/idd-skill"
category: "ループ・自律実行"
category_slug: "loops"
frame: "repositories"
kind: "repo"
tags: ["idd-skill", "ループエンジニアリング", "自己改善ループ", "GitHub", "CI/CD", "コードレビュー", "スキル", "Stars約12"]
source: "user"
source_name: "GitHub / kurone-kito"
added_date: "2026-12-13"
space_id: 161
---

# kurone-kito/idd-skill — Issue駆動でIssueが閉じるまで回し続けるループエンジニアリング・キット

## 概要

一回限りのプロンプトを、GitHubネイティブな納品ループに変えるIssue駆動開発（IDD）の導入キット（Stars約12、2026-12-13時点、MIT）。Starsは小さいが実運用の実績が際立つ: 2026年5月以来このリポジトリ自体がIDDで作られ、公開リポジトリだけでマージ済みPR1,700件超、プライベートな実務リポジトリを含め3,200件超のIssueをマージ済みPRに変えたとREADMEに明記する（2026年10月時点）。エージェントが対象Issueの発見・所有権の主張・ブランチでの実装・PR作成・レビュー対応・CI待ち・ポリシーに従ったマージ・後片付けまでを回し、フェーズ規則はリポジトリ内に置くMarkdown指示ファイルとして検査・fork・監査できる形で配る。

## 要点

- ループは Discover→Claim→Work→Submit PR→Review Loop→Merge→Cleanup の7フェーズ。各フェーズに名前付きの仕事、再開可能なマーカー、次のステップがある
- 衝突回避はIssueコメント上の所有権・ハートビートマーカーで行い、中央コーディネータなしで並列セッションが同じIssueを奪い合わない。状態はIssueコメントに残るため、どのエージェントでも推測なしに再開できる
- マージ前に鮮度・助言的レビュー状態・CI・未解決スレッド・コメントと選択したマージポリシーを再確認する。レビューコメントが「受け入れたが直されていない」状態で止まらない設計
- 対応エージェントは GitHub Copilot、Claude Code、Codex CLI、OpenCode、Grok Build、Cursor CLI、Antigravity CLI。レビューポリシーはプロファイルで差し替え可能
- 判断が要るIssueは既定で人を待つ。自動決定は dangerouslyAutoDecide を明示的に有効化した場合のみで、通常のCI・レビュー・Claimゲートはすべて通す

## リファレンス

- [リポジトリ（kurone-kito/idd-skill）](https://github.com/kurone-kito/idd-skill)
- [日本語README](https://github.com/kurone-kito/idd-skill/blob/main/README.ja.md)

## 元情報

- https://github.com/kurone-kito/idd-skill
