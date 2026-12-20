"""渲染 PDF 并检查每页内容是否落在页边距内。

用法：
    uv run python src/check_pdf_layout.py manuscript/review.pdf
    uv run python src/check_pdf_layout.py manuscript/review.pdf --preview 1 2 5

依赖 Poppler 的 pdftoppm 命令和 Pillow。脚本报告每页内容外接矩形与
最近的页边留白，用于发现图表越界、文字裁切和空白页。`--preview` 会把指定
页面降采样成字符图，便于在没有图像检视条件时确认版面结构。
"""

import argparse
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

MIN_SIDE_MARGIN_PX = 110
MIN_BOTTOM_MARGIN_PX = 60
DPI = 150


def render(pdf_path, out_dir):
    prefix = Path(out_dir) / "page"
    subprocess.run(
        ["pdftoppm", "-r", str(DPI), "-png", str(pdf_path), str(prefix)],
        check=True,
    )
    return sorted(Path(out_dir).glob("page*.png"))


def analyse(page_path):
    image = Image.open(page_path).convert("L")
    width, height = image.size
    mask = image.point(lambda value: 255 if value < 245 else 0)
    bbox = mask.getbbox()
    if bbox is None:
        return width, height, None
    return width, height, bbox


def preview(page_path, rows=46, cols=76):
    image = Image.open(page_path).convert("L")
    array = np.asarray(image)
    height, width = array.shape
    lines = []
    for row in range(rows):
        line = ""
        for col in range(cols):
            block = array[
                int(row * height / rows): int((row + 1) * height / rows),
                int(col * width / cols): int((col + 1) * width / cols),
            ]
            density = (block < 200).mean()
            line += "#" if density > 0.12 else "+" if density > 0.03 else "." if density > 0.005 else " "
        lines.append(line)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="检查 PDF 版面边距并可选输出字符预览")
    parser.add_argument("pdf", help="待检查的 PDF 路径")
    parser.add_argument("--preview", nargs="*", type=int, default=None, help="需要字符预览的页码")
    args = parser.parse_args()

    pdf_path = Path(args.pdf).resolve()
    if not pdf_path.exists():
        raise SystemExit(f"找不到文件: {pdf_path}")

    with tempfile.TemporaryDirectory() as temp_dir:
        pages = render(pdf_path, temp_dir)
        print(f"{pdf_path.name}: {len(pages)} 页，渲染分辨率 {DPI} dpi")
        print(f"{'页':>3} {'内容左':>6} {'内容右':>6} {'内容上':>6} {'内容下':>6} {'状态'}")
        for index, page in enumerate(pages, start=1):
            width, height, bbox = analyse(page)
            if bbox is None:
                print(f"{index:>3} {'-':>6} {'-':>6} {'-':>6} {'-':>6} 空白页")
                continue
            left, top, right, bottom = bbox
            side_ok = min(left, width - right) >= MIN_SIDE_MARGIN_PX
            bottom_ok = (height - bottom) >= MIN_BOTTOM_MARGIN_PX
            status = "正常" if (side_ok and bottom_ok) else "检查边距"
            print(
                f"{index:>3} {left:>6} {width - right:>6} {top:>6} {height - bottom:>6} {status}"
            )
        print(
            "说明：左右边距阈值 110 px，下边距阈值 60 px（容纳页码页脚）；"
            "顶部数值对应运行页眉，位于上边距内。"
        )

        if args.preview is not None:
            targets = args.preview or list(range(1, len(pages) + 1))
            for index in targets:
                if not 1 <= index <= len(pages):
                    continue
                print(f"\n===== 第 {index} 页字符预览 =====")
                print(preview(pages[index - 1]))


if __name__ == "__main__":
    main()
