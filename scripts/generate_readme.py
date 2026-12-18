#!/usr/bin/env python3
"""Regenerate README.md (the index) from the entry files in this repo.

Scans repositories/ and non-repo/ for *.md files, parses their
frontmatter (values are JSON-quoted), and rebuilds the index tables.
Run from the repo root:  python3 scripts/generate_readme.py
"""
import json, pathlib, re, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAT_ORDER = [
    ("concepts", "概念・基礎"),
    ("practice", "実践・構築"),
    ("skills", "スキル・プレイブック"),
    ("guardrails", "検証・ガードレール"),
    ("loops", "ループ・自律実行"),
    ("tools", "ツール・製品"),
    ("misc", "その他"),
]
FRAMES = [("repositories", "リポジトリ"), ("non-repo", "概念・サービス・実践事例（別枠）")]

def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    meta = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if not m:
            continue
        key, raw = m.group(1), m.group(2).strip()
        try:
            meta[key] = json.loads(raw)
        except Exception:
            meta[key] = raw
    return meta

def main():
    entries = []
    for frame, _label in FRAMES:
        base = ROOT / frame
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.md")):
            meta = parse_frontmatter(path.read_text(encoding="utf-8"))
            meta["_path"] = path.relative_to(ROOT).as_posix()
            entries.append(meta)
    total = len(entries)
    dates = [e.get("added_date", "") for e in entries if e.get("added_date")]
    latest = max(dates) if dates else "-"
    by_frame = collections.Counter(e.get("frame") for e in entries)
    by_cat = collections.Counter(e.get("category_slug") for e in entries)

    lines = []
    lines.append("# ハーネス知識ベース")
    lines.append("")
    lines.append("AI駆動開発における「ハーネス」関連の公開情報を、1情報1ファイルで整理した知識ベースです。")
    lines.append("ハーネス／ハーネスエンジニアリング／仕様駆動開発／テスト駆動開発／ループエンジニアリング／自己改善ループ／ガードレール／コードレビュー／CI・CD／GitHub Actions／AI Slop／認知負荷／Hooks／日本語の可読性などを対象に、継続収集中です。")
    lines.append("")
    lines.append(f"- 収録数: **{total}件**（リポジトリ {by_frame.get('repositories', 0)}件 / 別枠 {by_frame.get('non-repo', 0)}件）")
    lines.append(f"- 最終更新: {latest}")
    lines.append("- 形式: 1エントリ = 1 Markdownファイル（frontmatter にタイトル・URL・カテゴリ・タグ・追加日）")
    lines.append("- 要約は原文の転載ではなく独自に作成したものです。各エントリから元情報へリンクしています。")
    lines.append("")
    lines.append("## カテゴリ別件数")
    lines.append("")
    lines.append("| カテゴリ | 件数 |")
    lines.append("| --- | ---: |")
    for slug, label in CAT_ORDER:
        if by_cat.get(slug):
            lines.append(f"| {label} | {by_cat[slug]} |")
    lines.append("")
    lines.append("## 構成")
    lines.append("")
    lines.append("- `repositories/<カテゴリ>/` — 1リポジトリ = 1エントリのメイン枠")
    lines.append("- `non-repo/<カテゴリ>/` — リポジトリのない概念・サービス利用・実践事例の別枠")
    lines.append("- カテゴリフォルダ: concepts（概念・基礎）/ practice（実践・構築）/ skills（スキル・プレイブック）/ guardrails（検証・ガードレール）/ loops（ループ・自律実行）/ tools（ツール・製品）")
    lines.append("")
    for frame, frame_label in FRAMES:
        lines.append(f"## {frame_label}")
        lines.append("")
        for slug, cat_label in CAT_ORDER:
            group = [e for e in entries if e.get("frame") == frame and e.get("category_slug") == slug]
            if not group:
                continue
            group.sort(key=lambda e: (e.get("added_date", ""), e.get("space_id", 0)), reverse=True)
            lines.append(f"### {cat_label}（{len(group)}件）")
            lines.append("")
            lines.append("| タイトル | 元情報 | 追加日 |")
            lines.append("| --- | --- | --- |")
            for e in group:
                title = (e.get("title") or "").replace("|", "｜")
                url = e.get("url") or ""
                lines.append(f"| [{title}]({e['_path']}) | [リンク]({url}) | {e.get('added_date','')} |")
            lines.append("")
    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"README.md regenerated: {total} entries")

if __name__ == "__main__":
    main()
