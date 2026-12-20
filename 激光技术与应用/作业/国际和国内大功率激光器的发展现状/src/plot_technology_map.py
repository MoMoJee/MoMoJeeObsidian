"""生成技术路线示意框图（图 1）。

图中数值均取自 manuscript/references.bib 所列原始文献，
对应条目与页码见 data/evidence_matrix.csv。
"""

import textwrap
from pathlib import Path

import matplotlib.pyplot as plt

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Noto Sans CJK SC", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT = Path(__file__).resolve().parents[1] / "figures" / "technology_routes.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

COL_X = [0.015, 0.215, 0.445, 0.715]
COL_W = [0.19, 0.22, 0.26, 0.27]
COL_WRAP = [9, 11, 14, 14]
HEADERS = ["技术路线", "增益结构", "主要约束", "已核验代表指标"]

ROWS = [
    [
        "光纤激光器",
        "双包层泵浦、稀土掺杂纤芯、大模场面积",
        "受激布里渊与拉曼散射、模式不稳定性、端面损伤",
        "12.94 kW、M² 约 2.85；36 kW 为理论尺度上限",
    ],
    [
        "薄片／碟片固体",
        "薄晶体单面贴合热沉、平顶泵浦、近一维热流",
        "热透镜、热应力、泵浦均匀性、多程光路",
        "4.4 W、斜率效率 68%（1994）；预测 100 W（300 K）",
    ],
    [
        "大口径固体放大器",
        "多程放大、大口径光学元件、束线同步",
        "损伤阈值、波前质量、元件一致性、装置规模",
        "神光III 180 kJ/3 ns、60 TW；NIF 1.92 MJ 驱动能量",
    ],
    [
        "啁啾脉冲放大系统",
        "色散展宽、受控放大、光栅压缩",
        "非线性相位、色散失配、压缩效率、脉冲对比度",
        "1.5 PW（1999）；光纤 CPA 3.8 GW",
    ],
]

ROW_Y = [0.685, 0.517, 0.349, 0.181]
ROW_H = 0.142

fig, ax = plt.subplots(figsize=(8.0, 4.0), dpi=300)
ax.set_axis_off()


def draw_cell(x, y, width, height, text, wrap_width, *, bold=False, fill="#ffffff", fontsize=8.0):
    ax.add_patch(
        plt.Rectangle(
            (x, y),
            width,
            height,
            facecolor=fill,
            edgecolor="#4d4d4d",
            linewidth=0.7,
            transform=ax.transAxes,
            clip_on=False,
        )
    )
    ax.text(
        x + width / 2,
        y + height / 2,
        textwrap.fill(text, wrap_width),
        ha="center",
        va="center",
        fontsize=fontsize,
        fontweight="bold" if bold else "normal",
        linespacing=1.55,
        transform=ax.transAxes,
    )


for x, width, header in zip(COL_X, COL_W, HEADERS):
    draw_cell(x, 0.855, width, 0.08, header, 20, bold=True, fill="#e8eef5", fontsize=9.0)

for row_index, row in enumerate(ROWS):
    fill = "#ffffff" if row_index % 2 == 0 else "#f6f7f9"
    for x, width, wrap_width, text in zip(COL_X, COL_W, COL_WRAP, row):
        draw_cell(x, ROW_Y[row_index], width, ROW_H, text, wrap_width, fill=fill)

ax.text(
    0.5,
    0.06,
    "数值取自参考文献所列原始论文，测试条件见正文与证据矩阵。",
    ha="center",
    va="center",
    fontsize=7.8,
    color="#555555",
    transform=ax.transAxes,
)

fig.savefig(OUT, bbox_inches="tight")
fig.savefig(OUT.with_suffix(".pdf"), bbox_inches="tight")
print(OUT)
