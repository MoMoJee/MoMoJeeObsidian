"""生成图 1：自回归生成与掩码扩散生成的对比（概念图）。"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Noto Sans CJK SC"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["savefig.dpi"] = 300

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "figures"

TOKENS = ["今", "天", "天", "气", "很", "好"]
MASK = "[M]"
MASKED_STAGES = [
    [MASK] * 6,
    [MASK, MASK, MASK, "气", MASK, "好"],
    ["今", "天", "天", "气", "很", "好"],
]
STAGE_LABELS = ["$t=1$：全部掩码", "$t=0.5$：部分位置已确定", "$t=0$：全部确定"]

INK = "#1f2933"
MUTED = "#7b8794"
ACCENT = "#2f6f9f"
FILL_DONE = "#e8f0f7"
FILL_MASK = "#f2f2f2"


def draw_token(ax, x, y, text, w=0.52, h=0.42):
    filled = text != MASK
    box = FancyBboxPatch(
        (x - w / 2, y - h / 2),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.06",
        linewidth=1.0,
        edgecolor=ACCENT if filled else MUTED,
        facecolor=FILL_DONE if filled else FILL_MASK,
    )
    ax.add_patch(box)
    ax.text(
        x,
        y,
        text,
        ha="center",
        va="center",
        fontsize=11 if filled else 8.5,
        color=INK if filled else MUTED,
    )


def main():
    fig = plt.figure(figsize=(7.0, 4.3))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 2.15], hspace=0.18)

    xs = [1.0 + 0.95 * i for i in range(6)]
    x_left = 0.35
    x_right = xs[-1] + 0.45

    ax1 = fig.add_subplot(gs[0])
    ax1.set_xlim(x_left, x_right)
    ax1.set_ylim(0.25, 1.55)
    ax1.axis("off")
    ax1.text(x_left, 1.42, "(a) 自回归生成：从左到右逐个确定", fontsize=10.5, color=INK, ha="left")

    for x, tok in zip(xs, TOKENS):
        draw_token(ax1, x, 1.00, tok)
    for i in range(5):
        ax1.add_patch(
            FancyArrowPatch(
                (xs[i] + 0.29, 1.00),
                (xs[i + 1] - 0.29, 1.00),
                arrowstyle="-|>",
                mutation_scale=9,
                linewidth=0.9,
                color=MUTED,
            )
        )
    ax1.text(
        x_left,
        0.62,
        "第 $i$ 个 token 只能看到前 $i-1$ 个 token",
        fontsize=9,
        color=MUTED,
        ha="left",
    )

    ax2 = fig.add_subplot(gs[1])
    ax2.set_xlim(x_left, x_right)
    ax2.set_ylim(0.45, 4.15)
    ax2.axis("off")
    ax2.text(x_left, 4.02, "(b) 掩码扩散生成：迭代去掩码", fontsize=10.5, color=INK, ha="left")

    ys = [3.30, 2.20, 1.10]
    for y, stage, label in zip(ys, MASKED_STAGES, STAGE_LABELS):
        ax2.text(x_left + 0.05, y + 0.47, label, fontsize=9, color=INK, ha="left")
        for x, tok in zip(xs, stage):
            draw_token(ax2, x, y, tok)

    for y0, y1 in zip(ys[:-1], ys[1:]):
        ax2.add_patch(
            FancyArrowPatch(
                (x_right - 0.10, y0 - 0.29),
                (x_right - 0.10, y1 + 0.29),
                arrowstyle="-|>",
                mutation_scale=11,
                linewidth=1.0,
                color=ACCENT,
            )
        )

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    for suffix in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig1_generation_paradigms.{suffix}", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
