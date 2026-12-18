---
title: "【別枠・サービス利用】Visual Studio × GitHub Copilot — レガシーWindowsデスクトップ（C++/MFC、C#/WinForms・WPF）へのAI適用"
url: "https://learn.microsoft.com/en-us/visualstudio/ide/copilot-agent-mode?view=vs-2022"
category: "ツール・製品"
category_slug: "tools"
frame: "non-repo"
kind: "service"
tags: ["別枠", "サービス利用", "Windows", "デスクトップアプリ", "C++/MFC", "C#", "WinForms", "WPF", "GitHub Copilot", "モダナイゼーション"]
source: "user"
source_name: "Microsoft Learn / Visual Studio 公式"
added_date: "2026-11-25"
space_id: 31
---

# 【別枠・サービス利用】Visual Studio × GitHub Copilot — レガシーWindowsデスクトップ（C++/MFC、C#/WinForms・WPF）へのAI適用

## 概要

対象を C++/MFC と C#/WinForms・WPF に絞ったときの公式ルートをまとめた別枠エントリ。中心は Visual Studio の GitHub Copilot エージェントモードで、C++ 向けには IntelliSense の意味情報をエージェントに渡す C++ コード編集ツール（参照の横断検索、型・宣言・スコープの理解、クラス継承階層、呼び出しチェーン）が用意され、大規模な MFC 系コードベースの横断リファクタリングを狙える。C# 側には GitHub Copilot upgrade（旧 modernization）エージェントがあり、WinForms / WPF を含む .NET Framework アプリの .NET 8 以降への移行を、評価→計画→実行の3段階で支援する。

## 要点

- C++ コード編集ツールは get_symbol_call_hierarchy（呼び出し階層）と get_symbol_class_hierarchy（クラス階層）が核。テキスト検索ではなく意味理解で編集するため、MFC のような継承とマクロの多いコードで精度が上がる設計。前提は「C++ によるデスクトップ開発」ワークロードと IntelliSense が効く状態
- Copilot upgrade の対象に WPF と Windows Forms が明記され、移行元は .NET Framework 全版→.NET 8以降（または 4.8.1）。C++ 向けテクノロジーパックもあり、CMake / MSBuild のビルドツールアップグレードが対象
- upgrade の進め方はハーネス的: 状態はすべて .github/upgrades/ 配下の Markdown（assessment.md、plan.md、tasks.md 等）に保存され、セッションや IDE を跨いで再開できる。各タスクに検証基準があり、タスクごとにコミットされる
- 開始方法は Visual Studio でソリューションを右クリックして Modernize、または Copilot Chat で @Modernize。フローは Guided（段階ごとに人が確認）と Automatic（ブロッカー以外止まらない）を切り替えられる
- 注意: MFC そのものを別フレームワークへ移す公式シナリオはない。MFC への効きどころはコード理解・横断リファクタ・ビルドツールの更新であり、移行支援が厚いのは C# 側（WinForms/WPF の .NET 化）

## リファレンス

- [Visual Studio エージェントモード（Microsoft Learn）](https://learn.microsoft.com/en-us/visualstudio/ide/copilot-agent-mode?view=vs-2022)
- [GitHub Copilot upgrade 概要（Microsoft Learn）](https://learn.microsoft.com/ka-ge/dotnet/core/porting/github-copilot-upgrade/overview)
- [C++ コード編集ツールの解説（C++ Team Blog）](https://devblogs.microsoft.com/cppblog/perform-wide-sweeping-refactors-using-c-code-editing-tools-for-github-copilot/)
- [実践記事: Copilot モダン化で WinForms アプリ（.NET Framework 4.8）を .NET 10 へ移行（MESCIUS devlog）](https://devlog.mescius.jp/github-copilot-app-modernization-windows-forms-dotnet-10/)
- [実践ガイド: WinForms & WPF を .NET Framework から .NET 10 へ（DevExpress Community）](https://community.devexpress.com/Blogs/news/archive/2026/07/12/migrating-winforms-amp-wpf-from-net-framework-to-net-10.aspx)

## 元情報

- https://learn.microsoft.com/en-us/visualstudio/ide/copilot-agent-mode?view=vs-2022
