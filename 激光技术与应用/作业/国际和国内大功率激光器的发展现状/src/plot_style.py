"""项目统一绘图样式。

依据《POFSS 论文行文与绘图规范》：
- 先确定图在正文中的实际宽度，再设置画布与字号；
- 双栏正文图宽取 160 mm（本项目 A4、左右 2.35 cm 版心约 163 mm）；
- 图中文字 8–9 pt，与正文观感一致；
- 每张图导出矢量 PDF、SVG 与 600 dpi PNG。
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

FIGURE_WIDTH_MM = 160.0
TEXT_PT = 9.0
SMALL_PT = 8.0

# 色觉差异友好的配色，跨图同一含义使用同一颜色
COLOR = {
    "fibre": "#2f6f9f",
    "solid": "#c8734a",
    "disk": "#c8734a",
    "cpa": "#5b8c5a",
    "combine": "#8a6aae",
    "limit": "#9a9a9a",
    "warn": "#b23b3b",
    "line": "#3a3a3a",
    "fill": "#eef2f6",
    "fill_alt": "#f7f5f0",
}

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "figures"


def mm(value: float) -> float:
    """毫米换算为英寸。"""

    return value / 25.4


def apply_style() -> None:
    plt.rcParams.update(
        {
            "font.sans-serif": [
                "Microsoft YaHei",
                "SimHei",
                "Noto Sans CJK SC",
                "DejaVu Sans",
            ],
            "axes.unicode_minus": False,
            "font.size": TEXT_PT,
            "axes.labelsize": TEXT_PT,
            "axes.titlesize": TEXT_PT,
            "xtick.labelsize": SMALL_PT,
            "ytick.labelsize": SMALL_PT,
            "legend.fontsize": SMALL_PT,
            "axes.linewidth": 0.8,
            "axes.edgecolor": "#4d4d4d",
            "xtick.color": "#4d4d4d",
            "ytick.color": "#4d4d4d",
            "axes.labelcolor": "#2b2b2b",
            "text.color": "#2b2b2b",
            "figure.dpi": 120,
            "savefig.dpi": 600,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.02,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "svg.fonttype": "none",
        }
    )


def new_figure(height_mm: float, *, width_mm: float = FIGURE_WIDTH_MM):
    apply_style()
    return plt.subplots(figsize=(mm(width_mm), mm(height_mm)))


def save(fig, stem: str) -> list[Path]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    report_overlaps(fig)
    written = []
    for suffix in (".pdf", ".svg", ".png"):
        path = OUTPUT_DIR / f"{stem}{suffix}"
        fig.savefig(path)
        written.append(path)
    plt.close(fig)
    return written


def report_overlaps(fig, threshold: float = 0.30) -> None:
    """检查同一画布内文本是否明显重叠，用于替代肉眼检查的机械初筛。"""

    from matplotlib.transforms import Bbox

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    entries = []
    for ax in fig.axes:
        for artist in ax.texts:
            label = artist.get_text().strip()
            if not label:
                continue
            entries.append((label, artist.get_window_extent(renderer)))

    for index, (label_a, box_a) in enumerate(entries):
        for label_b, box_b in entries[index + 1:]:
            if not box_a.overlaps(box_b):
                continue
            overlap = Bbox.intersection(box_a, box_b)
            if overlap is None:
                continue
            area = overlap.width * overlap.height
            smaller = min(box_a.width * box_a.height, box_b.width * box_b.height)
            if smaller > 0 and area / smaller > threshold:
                print(f"[文本重叠] {label_a!r} <-> {label_b!r} 占比 {area / smaller:.0%}")


def panel_tag(ax, text: str, *, x: float = 0.0, y: float = 1.02) -> None:
    ax.text(x, y, text, transform=ax.transAxes, ha="left", va="bottom", fontweight="bold")
