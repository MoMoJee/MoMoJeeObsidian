"""检查 review.pdf 的页面尺寸、文本边距与页数。

依赖 TeX Live 自带的 pdftotext，用 -bbox-layout 输出的 XML 读取每个词的位置。
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

DEFAULT_PDF = Path(__file__).resolve().parents[1] / "manuscript" / "review.pdf"
PDF = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_PDF
MARGIN_CM = 2.35
CM_TO_PT = 28.3465
FOOTER_PT = 2.0 * CM_TO_PT
MIN_MARGIN_PT = 1.9 * CM_TO_PT


def main() -> int:
    if not PDF.exists():
        print(f"missing {PDF}")
        return 1

    with tempfile.TemporaryDirectory() as tmp:
        xml_path = Path(tmp) / "layout.xml"
        subprocess.run(
            ["pdftotext", "-bbox-layout", str(PDF), str(xml_path)],
            check=True,
        )
        root = ET.parse(xml_path).getroot()

    problems = []
    pages = root.findall(".//{*}page")
    for idx, page in enumerate(pages, start=1):
        width = float(page.get("width"))
        height = float(page.get("height"))
        words = [
            w for w in page.findall(".//{*}word")
            if float(w.get("yMin")) < height - FOOTER_PT
        ]
        if not words:
            continue
        left = min(float(w.get("xMin")) for w in words)
        right = width - max(float(w.get("xMax")) for w in words)
        top = min(float(w.get("yMin")) for w in words)
        bottom = height - max(float(w.get("yMax")) for w in words)
        if min(left, right, top, bottom) < MIN_MARGIN_PT:
            problems.append(
                f"page {idx}: margins L={left/CM_TO_PT:.2f} R={right/CM_TO_PT:.2f} "
                f"T={top/CM_TO_PT:.2f} B={bottom/CM_TO_PT:.2f} cm"
            )

    print(f"pages: {len(pages)}")
    print(f"page size: {float(pages[0].get('width'))/CM_TO_PT:.2f} x "
          f"{float(pages[0].get('height'))/CM_TO_PT:.2f} cm")
    if problems:
        print("margin check failed:")
        for line in problems:
            print("  " + line)
        return 1
    print(f"body margin check passed (>= {MIN_MARGIN_PT/CM_TO_PT:.2f} cm); footer excluded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
