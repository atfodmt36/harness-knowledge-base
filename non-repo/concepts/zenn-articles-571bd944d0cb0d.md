---
title: "Claude Code のハーネスとは何か"
url: "https://zenn.dev/salt2/articles/571bd944d0cb0d?redirected=1"
category: "概念・基礎"
category_slug: "concepts"
frame: "non-repo"
kind: "concept"
tags: ["ハーネス", "ハーネスエンジニアリング", "AI駆動開発", "Hooks", "ループエンジニアリング"]
source: "auto"
source_name: "zenn.dev"
added_date: "2026-11-26"
space_id: 54
---

# Claude Code のハーネスとは何か

## 概要

Claude Codeを単発ではなくプロジェクトに継続的に組み込むと、コンテキストウィンドウの有限性とセッション終了による記憶喪失という構造的制約が顕在化する。本記事はこれへの対処として、ハーネスを.claude/配下のファイル群でClaude Codeをプロジェクト固有の作業環境として整備する設計と定義し直す。基軸は「いつ・何をコンテキストに入れるか」の管理であり、各構成要素の注入タイミングの使い分け、連動とフィードバックループによる自律的実行を解説する。さらに/setup-harnessによる自動生成とソリューション設計自動化の実装例で具体化している。

## 要点

- 狭義のハーネスは.claude/配下の7要素の総称：CLAUDE.md（全体指示）、Rules（パス別規約）、Skills（再利用ワークフロー）、Subagents（特化エージェント）、Settings（権限制御）、Hooks（イベント駆動シェル実行）、Agent Memory（永続記憶）。広義にはAnthropicが『Claudeを呼び出しツール呼び出しを関連インフラにルーティングするループ』と定義し、Claude Code自体が一例とされる
- 継続利用の課題はモデル能力ではなく構造的制約：コンテキストウィンドウは有限で、会話が終われば記憶は失われる。ハーネスはその制約下でプロジェクト文脈を与える仕組みと位置づけられる
- 設計思想は『各構成要素はモデルが自分でできないことの仮定をエンコードしている』ことであり、基軸はコンテキスト管理。CLAUDE.mdは常時注入（200行以下推奨）、Rulesは該当ファイル編集時のみ条件付き注入、Skillsは呼び出し時のみオンデマンド注入、Subagentsは別ウィンドウで実行し要約のみをメインに返す、と注入タイミングを使い分ける
- Skillを複数作るだけではハーネスは成立しない。要件は構成要素間に流れを作る『連動』（チェーン設計）とフィードバックループであり、この2つが揃って初めて細かい指示なしの自律的実行が可能になる
- 自律性への寄与：CLAUDE.md/Rulesで前提の繰り返し指示が不要に、Skillで『調査→計画→実装→レビュー』を/refactorのように一発起動、Subagentでメインのコンテキストを清浄に保持、Settings/Hooksで安全境界を構造的に保証。人間がゲートキーパーとして残るのは設計判断・外部に影響する操作・ハーネス自体の改変のみ
- 自動生成コマンド/setup-harnessと、ソリューション設計自動化ハーネスの実装例を通じて、定義から実際の動作までを順に検証している。効果の一つとしてCLAUDE.md・Rules・Agent Memoryによるセッションを跨いだ記憶の引き継ぎが挙げられる

## リファレンス

- [Claude Code のハーネスとは何か（Zenn）](https://zenn.dev/salt2/articles/571bd944d0cb0d?redirected=1)
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [Anthropic: Harness design for long-running application development](https://www.anthropic.com/engineering/harness-design-long-running-apps)

## 元情報

- https://zenn.dev/salt2/articles/571bd944d0cb0d?redirected=1
