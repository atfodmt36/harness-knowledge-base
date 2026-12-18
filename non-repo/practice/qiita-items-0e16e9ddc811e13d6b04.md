---
title: "【別枠・実践】これ1本でわかる：AIが動くハーネスの整え方と育て方（Qiita / miruky）"
url: "https://qiita.com/miruky/items/0e16e9ddc811e13d6b04"
category: "実践・構築"
category_slug: "practice"
frame: "non-repo"
kind: "practice"
tags: ["別枠", "実践", "ハーネスエンジニアリング", "Hooks", "mutation testing", "ガイドとセンサー", "AGENTS.md", "日本語"]
source: "user"
source_name: "Qiita / miruky"
added_date: "2026-12-12"
space_id: 156
---

# 【別枠・実践】これ1本でわかる：AIが動くハーネスの整え方と育て方（Qiita / miruky）

## 概要

会議室予約CLI（Python、domain/service/storage/cli の4層、ruff・mypy・pytest付き）という見本リポジトリを実際に作り、Claude Code と Codex の両方で同じ決まりで走らせながら、ハーネスに何を置きどう育てるかを一通り実演した日本語の総合ガイド。ハーネスの部品を「ガイド（動く前に伝える）／センサー（動いた後に確かめる）」×「計算的／推論的」の2軸で整理し、AGENTS.md は40行の目次に絞る、確認は make check の1本に統一する、エラーメッセージに直し方と理由の置き場所まで書く、Stop フックで make check を強制する、簡易ミューテーションチェックでテストの見逃しを炙り出す、ハーネス自体の検査 check_harness.py を CI で回す、といった具体策を実測付きで示す。無策のリポジトリで Opus に同じ依頼を15回解かせた実験では、落ちた項目は報告言語・終了前チェック・触ってはいけないファイルなど「コードからは決まらない決まり」に集中した、という観察も含む。

## 要点

- ガイド／センサーの2軸整理: ガイドだけでは守られたか確かめられず、センサーだけでは同じ失敗を繰り返す。センサーで見つけた失敗をガイドへ戻すのが「育てる」ループ
- AGENTS.md は40行・見出し5つの目次に絞り、コードから分かることは書かない。行数上限を超えたら CI が落とす仕掛けまで見本に入っている
- 確認コマンドは make check の1本に統一し、人・エージェント・CI が同じものを使う。出力は通ったとき短く、落ちたときだけ詳しく
- リンタ／検査のエラーメッセージは「場所・違反・直し方・理由の記録へのパス」を含み、それ自体がエージェントへの次の指示になる（OpenAI・ベッケラーの実践と同型）
- フックは SessionStart／PreToolUse／PostToolUse／Stop の4イベントを使い、Stop では make check が落ちたら終了コード2で差し戻す。直らない場合は回数上限で人の確認へ上げる
- 簡易ミューテーションチェック（決まりを6か所書き換えてテストが落ちるか）で半分の見逃しを発見。テストが全部通ることと決まりを守れていることは別、という検証観点を示す

## リファレンス

- [原典（Qiita記事）](https://qiita.com/miruky/items/0e16e9ddc811e13d6b04)
- [関連: OpenAI Harness engineering](https://openai.com/index/harness-engineering/)
- [関連: Martin Fowler サイトのハーネスエンジニアリング解説](https://martinfowler.com/articles/harness-engineering.html)

## 元情報

- https://qiita.com/miruky/items/0e16e9ddc811e13d6b04
