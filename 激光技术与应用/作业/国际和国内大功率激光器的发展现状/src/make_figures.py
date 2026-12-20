"""生成综述中自行绘制的图件。

运行：
    uv run python src/make_figures.py

本脚本只生成图 1（比较框架）。综述中的其余图件来自公开论文插图，
由 src/collect_source_figures.py 从 data/processed/ 复制并统一命名，
来源记录见 docs/图件来源映射.csv。
"""

from pathlib import Path

from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

from plot_style import COLOR, new_figure, save

OUT = Path(__file__).resolve().parents[1] / "figures"


def box(ax, x, y, w, h, text, *, ec, fc="#ffffff", fs=8.0, bold=False, radius=0.012):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle=f"round,pad=0.004,rounding_size={radius}",
            linewidth=0.8,
            edgecolor=ec,
            facecolor=fc,
            transform=ax.transAxes,
        )
    )
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fs,
        fontweight="bold" if bold else "normal",
        linespacing=1.45,
        transform=ax.transAxes,
    )


def arrow(ax, p0, p1, *, color="#4d4d4d", style="-|>", lw=0.9):
    ax.add_patch(
        FancyArrowPatch(
            p0,
            p1,
            arrowstyle=style,
            mutation_scale=8,
            linewidth=lw,
            color=color,
            transform=ax.transAxes,
            shrinkA=0,
            shrinkB=0,
        )
    )


def fig1_framework():
    fig, ax = new_figure(82)
    ax.set_axis_off()

    needs = ["工业加工与制造", "惯性约束聚变", "强场与超快科学", "空间与定向能"]
    metrics = ["平均功率·亮度", "单发能量·峰值功率", "效率·可靠性·成本"]
    routes = ["光纤激光器", "薄片／碟片固体", "大口径固体放大器", "啁啾脉冲放大"]
    limits = ["热管理", "非线性散射", "光学损伤", "模式不稳定", "时空与对比度"]

    ax.text(0.5, 0.965, "应用需求决定指标口径，指标口径决定技术路线的比较方式",
            ha="center", va="center", fontsize=9.0, fontweight="bold", transform=ax.transAxes)

    for index, text in enumerate(needs):
        box(ax, 0.02 + index * 0.245, 0.775, 0.225, 0.115, text,
            ec=COLOR["line"], fc=COLOR["fill"], fs=8.0)
    for index, text in enumerate(metrics):
        box(ax, 0.055 + index * 0.31, 0.525, 0.275, 0.115, text,
            ec=COLOR["combine"], fc="#f2eef7", fs=8.0)
    for index, text in enumerate(routes):
        key = ["fibre", "disk", "solid", "cpa"][index]
        box(ax, 0.02 + index * 0.245, 0.275, 0.225, 0.115, text,
            ec=COLOR[key], fc="#ffffff", fs=8.0, bold=True)

    ax.add_patch(
        Rectangle((0.02, 0.055), 0.96, 0.115, transform=ax.transAxes,
                  facecolor="#faf1f1", edgecolor=COLOR["warn"], linewidth=0.8)
    )
    for index, text in enumerate(limits):
        ax.text(0.165 + index * 0.168, 0.112, text, ha="center", va="center",
                fontsize=8.0, transform=ax.transAxes)
    ax.text(0.032, 0.112, "共同约束", ha="left", va="center", fontsize=7.5,
            fontweight="bold", color=COLOR["warn"], transform=ax.transAxes)

    for x in (0.135, 0.375, 0.615, 0.855):
        arrow(ax, (x, 0.770), (x, 0.648))
    for x in (0.192, 0.5, 0.808):
        arrow(ax, (x, 0.520), (x, 0.398))
    for x in (0.135, 0.375, 0.615, 0.855):
        arrow(ax, (x, 0.270), (x, 0.178), color=COLOR["warn"])

    return save(fig, "fig1_framework")


def main():
    for path in fig1_framework():
        print(path)


if __name__ == "__main__":
    main()
