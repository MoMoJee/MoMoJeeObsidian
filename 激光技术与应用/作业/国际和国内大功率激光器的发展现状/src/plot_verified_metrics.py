"""生成已核验功率指标对比图（图 2）。

数据来源与页码见 data/evidence_matrix.csv：
    P0-03 Dawson 2008      36 kW 理论尺度上限（衍射极限，非实测）
    P0-09 Eidam 2011       光纤 CPA 3.8 GW 峰值功率
    P1-01 Abu-Shawareb 2022  NIF 峰值激光功率 441 TW
    P1-05 Perry 1999       拍瓦系统 1.5 PW
    P1-CN-02 Zheng 2016    神光III 60 TW
    P1-CN-04 Wang 2025     2.04 kW，M² 1.33/1.22
    P1-CN-05 Wang 2022     12.94 kW，M² 约 2.85
    P2-CN-01 Shu 2026      5.09 kW，M² 小于 1.2
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Noto Sans CJK SC", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT = Path(__file__).resolve().parents[1] / "figures" / "verified_metrics.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

fibre_labels = ["1035 nm\n简单 MOPA", "低 NA 保偏\n光纤", "LD 泵浦\n大模场放大器", "理论尺度\n上限"]
fibre_power = [2.04, 5.09, 12.94, 36.0]
fibre_note = ["M² 1.33/1.22", "M² < 1.2", "M² 约 2.85", "衍射极限，非实测"]
fibre_color = ["#4c78a8", "#4c78a8", "#4c78a8", "#b0b0b0"]

peak_labels = ["光纤 CPA", "神光III", "NIF", "拍瓦系统"]
peak_power = [3.8e9, 6.0e13, 4.41e14, 1.5e15]
peak_note = ["3.8 GW", "60 TW", "441 TW", "1.5 PW"]


def log_tick(value, _position):
    if value >= 1e15:
        return f"{value / 1e15:g} PW"
    if value >= 1e12:
        return f"{value / 1e12:g} TW"
    if value >= 1e9:
        return f"{value / 1e9:g} GW"
    if value >= 1e3:
        return f"{value / 1e3:g} kW"
    return f"{value:g} W"


fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.5), dpi=300, gridspec_kw={"width_ratios": [1, 1]})

ax = axes[0]
y_positions = range(len(fibre_labels))
ax.barh(list(y_positions), fibre_power, color=fibre_color, height=0.55)
ax.set_xscale("log")
ax.set_xlim(1, 200)
ax.set_yticks(list(y_positions))
ax.set_yticklabels(fibre_labels, fontsize=8.5)
ax.invert_yaxis()
ax.set_xlabel("平均输出功率（对数坐标，kW）", fontsize=8.5)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:g}"))
ax.tick_params(axis="x", labelsize=8)
ax.grid(axis="x", linestyle=":", linewidth=0.6, color="#bbbbbb")
ax.set_axisbelow(True)
for index, (power, note) in enumerate(zip(fibre_power, fibre_note)):
    ax.text(power * 1.15, index, note, va="center", fontsize=7.6, color="#333333")
ax.set_title("(a) 光纤激光器：已核验平均功率", fontsize=9.5)

ax = axes[1]
positions = range(len(peak_labels))
ax.barh(list(positions), peak_power, color="#e1734b", height=0.55)
ax.set_xscale("log")
ax.set_xlim(1e9, 1e17)
ax.set_yticks(list(positions))
ax.set_yticklabels(peak_labels, fontsize=8.5)
ax.invert_yaxis()
ax.set_xlabel("峰值功率（对数坐标）", fontsize=8.5)
ax.xaxis.set_major_formatter(FuncFormatter(log_tick))
ax.tick_params(axis="x", labelsize=8)
ax.grid(axis="x", linestyle=":", linewidth=0.6, color="#bbbbbb")
ax.set_axisbelow(True)
for index, (power, note) in enumerate(zip(peak_power, peak_note)):
    ax.text(power * 1.3, index, note, va="center", fontsize=7.6, color="#333333")
ax.set_title("(b) 高能与超快系统：峰值功率", fontsize=9.5)

fig.text(
    0.5,
    0.015,
    "两组指标分属平均功率与峰值功率，运行方式、脉宽和重复频率不同，仅用于量级比较。",
    ha="center",
    fontsize=7.6,
    color="#555555",
)
fig.tight_layout(rect=(0, 0.05, 1, 1))

fig.savefig(OUT, bbox_inches="tight")
fig.savefig(OUT.with_suffix(".pdf"), bbox_inches="tight")
print(OUT)
