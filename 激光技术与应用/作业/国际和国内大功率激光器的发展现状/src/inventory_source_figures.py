"""列出 MinerU 解析结果中的插图文件名、像素尺寸与图题。

用法：
    uv run python src/inventory_source_figures.py
    uv run python src/inventory_source_figures.py --ref P0-01

默认写入 tmp/source_figures_inventory.md，避免在 GBK 控制台下打印非 ASCII 字符。

输出为 Markdown 表格，可直接粘贴到 docs/图件清单.md 的来源图件小节。
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_ROOT = PROJECT_ROOT / "data" / "processed"

IMAGE_LINE = re.compile(r"!\[\]\((?P<path>images/[^)]+)\)")
CAPTION_LINE = re.compile(r"^\s*(图|Fig\.?|Figure)\s*\d+")


def image_size(path: Path) -> str:
    try:
        with Image.open(path) as handle:
            return f"{handle.width}×{handle.height}"
    except Exception:  # pragma: no cover - 仅用于目录输出
        return "?"


def collect(fulltext: Path) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    lines = fulltext.read_text(encoding="utf-8", errors="ignore").splitlines()
    for index, line in enumerate(lines):
        match = IMAGE_LINE.search(line)
        if not match:
            continue
        rel = match.group("path")
        absolute = fulltext.parent / rel
        caption = ""
        for probe in lines[index + 1 : index + 5]:
            text = probe.strip()
            if text and not IMAGE_LINE.search(probe):
                caption = CAPTION_LINE.sub(lambda m: m.group(0), text)
                caption = text
                break
        rows.append((rel, image_size(absolute), caption[:160]))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ref", default=None, help="只输出匹配该前缀的文献编号")
    parser.add_argument(
        "--out",
        default=str(PROJECT_ROOT / "tmp" / "source_figures_inventory.md"),
        help="输出文件路径",
    )
    args = parser.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []
    for folder in sorted(PROCESSED_ROOT.iterdir()):
        fulltext = folder / "fulltext.md"
        if not fulltext.is_file():
            continue
        if args.ref and not folder.name.startswith(args.ref):
            continue
        rows = collect(fulltext)
        if not rows:
            continue
        lines.append(f"\n### {folder.name}\n")
        for rel, size, caption in rows:
            lines.append(f"- `{rel}` ({size}) — {caption}")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out_path} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
