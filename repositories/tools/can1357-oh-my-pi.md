---
title: "can1357/oh-my-pi — IDE（LSP/DAP）を配線したコーディングエージェントハーネス（omp）"
url: "https://github.com/can1357/oh-my-pi"
category: "ツール・製品"
category_slug: "tools"
frame: "repositories"
kind: "repo"
tags: ["エージェントハーネス", "LSP", "DAP", "IDE統合", "Pi", "TypeScript", "Rust", "Stars約4.2万"]
source: "auto"
source_name: "GitHub / can1357 (Stencil Labs)"
added_date: "2027-01-01"
space_id: 288
---

# can1357/oh-my-pi — IDE（LSP/DAP）を配線したコーディングエージェントハーネス（omp）

## 概要

Pi（badlogic/pi-mono）のフォークとして開発されるコーディングエージェント「omp」で、IDEが知っている情報をエージェントにも渡すことを核にするハーネス（Stars約4.2万、Forks約5,100、2027-01-01時点、MIT、TypeScript＋Rustコア約8万行）。60以上のモデルプロバイダ、31の組み込みツールに加え、LSP操作14種とDAP（デバッガ）操作28種を備え、読み取りは要約スニペット、編集は初回で当たる形式に整えるなど、各ツールを実測で磨く「benchmaxxed」を掲げる。READMEの比較では、編集形式の改善だけで弱いモデルの成功率が大きく上がる例（Grok Code Fast 1で6.7%→68.3%）を示し、モデルではなくハーネス側の道具立てが成果を決めるという主張を裏付ける。セッション・設定・git worktreeを ~/.omp に保持し、macOS／Linux／Windowsに対応する。

## 要点

- LSP 14操作・DAP 28操作をエージェントの道具に組み込み、IDEの診断・定義・参照・デバッグ情報をそのまま使える。ツール表面の設計がハーネスの中心
- ツールごとの実測改善を公開: 編集形式を直すだけで同一モデルの成功率が10倍になった例など、「同じモデルでもハーネスで変わる」証拠をREADMEに集約
- 60以上のプロバイダと31の組み込みツールを持ち、読み取りは全文ダンプでなく要約スニペットを返すなど、コンテキスト消費を抑える既定値が随所にある
- Piフォークとしてオープンに開発され、インストーラはSHA-256検証つき。Bun／Homebrew／Nix／mise等複数の導入経路がある

## リファレンス

- [リポジトリ（can1357/oh-my-pi）](https://github.com/can1357/oh-my-pi)
- [公式サイト（omp.sh）](https://omp.sh)

## 元情報

- https://github.com/can1357/oh-my-pi
