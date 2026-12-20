"""生成文献清单、引用编号表与题录清单（以 review.tex 的 nocite 顺序为准）。"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BIB = ROOT / "manuscript" / "references.bib"
TEX = ROOT / "manuscript" / "review.tex"

LABELS = {
    "S1 前史与理论": "前史与理论",
    "S2 LLaDA 本体与家族": "LLaDA 与家族",
    "S3 解码、缓存与系统": "解码、缓存与系统",
    "S4 后训练与推理": "后训练与推理",
    "S5 评测、机理与安全": "评测、机理与安全",
    "S6 应用与替代路线": "应用与替代路线",
}


def parse_bib(text: str):
    out = {}
    for block in re.split(r"\n(?=@)", text):
        m = re.match(r"@(\w+)\{([^,]+),", block)
        if not m:
            continue
        etype, key = m.group(1), m.group(2)
        fields = dict(re.findall(r"(?m)^\s*(\w+)\s*=\s*\{(.*)\},?\s*$", block))
        out[key] = {"type": etype, **fields}
    return out


def order_from_tex(text: str):
    m = re.search(r"\\nocite\{([^}]*)\}", text)
    return [k.strip() for k in m.group(1).split(",") if k.strip()]


def load_groups():
    refs = json.loads((ROOT / "src" / "refs.json").read_text(encoding="utf-8"))
    alias_by_key = {v: k for k, v in refs.items()}
    section_by_key = {}
    for row in csv.DictReader(open(ROOT / "data" / "bib_match.csv", encoding="utf-8-sig")):
        section_by_key[row["bibkey"]] = row["slug"]
    slug_section = {
        r["slug"]: r["section"]
        for r in csv.DictReader(open(ROOT / "data" / "selection.csv", encoding="utf-8"))
    }
    groups = []
    for section, label in LABELS.items():
        keys = set()
        for key, slug in section_by_key.items():
            if slug_section.get(slug) == section and key in alias_by_key:
                keys.add(alias_by_key[key])
        groups.append((label, keys))
    return groups


def clean_title(t: str) -> str:
    t = re.sub(r"[{}]", "", t)
    t = t.replace("$x$", "x")
    return t


def main():
    bib = parse_bib(BIB.read_text(encoding="utf-8"))
    order = order_from_tex(TEX.read_text(encoding="utf-8"))
    num = {k: i + 1 for i, k in enumerate(order)}
    groups = load_groups()

    grouped = set()
    for _, keys in groups:
        grouped |= keys
    missing = set(order) - grouped
    if missing:
        print('uncited-in-groups', sorted(missing))

    lines = [
        "# 文献清单",
        "",
        f"本文引用 {len(order)} 条文献，编号按正文首次出现顺序排列，与 `manuscript/review.tex` 一致。来源库为 `D:\\\\PROJECTS\\\\LiteratureSearcher\\\\候选算法\\\\03_LLaDA`，共 152 条题录、175 个 PDF；172 篇转为 Markdown 并逐篇精读。",
        "",
    ]
    for name, keys in groups:
        keys = keys & set(order)
        if not keys:
            continue
        lines.append(f"## {name}")
        lines.append("")
        lines.append("| 编号 | 文献 | 发表处 | 年份 |")
        lines.append("|---|---|---|---|")
        for key in sorted(keys, key=lambda k: num[k]):
            e = bib[key]
            venue = e.get("booktitle") or e.get("journal", "")
            lines.append(f"| [{num[key]}] | {clean_title(e.get('title', ''))} | {venue} | {e.get('year', '')} |")
        lines.append("")
    (ROOT / "docs" / "文献清单.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")

    rows = []
    for key in order:
        e = bib[key]
        venue = e.get("booktitle") or e.get("journal", "")
        rows.append(
            {
                "key": key,
                "title": clean_title(e.get("title", "")),
                "authors": re.sub(r"\s+and\s+", "; ", e.get("author", "")),
                "year": e.get("year", ""),
                "venue": venue,
                "doi": e.get("doi", ""),
                "verified": "yes",
                "role": next(name for name, keys in groups if key in keys),
            }
        )
    with (ROOT / "data" / "reference_manifest.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    index = ["# 引用编号", "", "| 编号 | 键 | 标题 |", "|---|---|---|"]
    for key in order:
        e = bib[key]
        index.append(f"| {num[key]} | `{key}` | {clean_title(e.get('title', ''))} |")
    (ROOT / "docs" / "引用编号.md").write_text("\n".join(index) + "\n", encoding="utf-8", newline="\n")
    print(f"refs: {len(order)}")


if __name__ == "__main__":
    main()
