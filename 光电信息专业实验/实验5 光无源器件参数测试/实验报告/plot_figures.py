import json
import math
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["font.size"] = 10

out_dir = Path(r"D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian\光电信息专业实验\实验5 光无源器件参数测试\实验报告")
fig_dir = out_dir / "figures"
fig_dir.mkdir(parents=True, exist_ok=True)

def dbm(uw):
    return 10 * math.log10(uw / 1000.0)

def loss_db(pin, pout):
    return 10 * math.log10(pin / pout)

# 1. Fixed attenuator
pin_att = 947.0
fixed_rows = [
    (3, 453.0),
    (5, 259.6),
    (7, 196.9),
    (10, 85.2),
    (15, 35.8),
    (20, 10.7),
]
nom = np.array([r[0] for r in fixed_rows], dtype=float)
pout_att = np.array([r[1] for r in fixed_rows], dtype=float)
il_att = np.array([loss_db(pin_att, p) for p in pout_att])
diff_att = il_att - nom

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.4), dpi=300)
x_line = np.linspace(0, 22, 100)
ax1.plot(x_line, x_line, "--", color="#666666", lw=1.2, label="理想等值线 $IL=A_{\\mathrm{nom}}$")
ax1.plot(nom, il_att, "o-", color="#1f5aa6", lw=1.8, markersize=5.5, label="实测插入损耗 $IL$")
for x, y in zip(nom, il_att):
    ax1.annotate(f"{y:.2f}", (x, y), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=8.5)
ax1.set_xlim(1.5, 21.8)
ax1.set_ylim(1.5, 22.2)
ax1.set_xlabel("标称衰减值 $A_{\\mathrm{nom}}$ / dB")
ax1.set_ylabel("实测插入损耗 $IL$ / dB")
ax1.set_title("(a) 实测插入损耗与标称衰减值对比", fontsize=10)
ax1.grid(True, linestyle=":", alpha=0.55)
ax1.legend(loc="upper left", frameon=True, fontsize=8.5)

colors = ["#2b6cb0" if d >= 0 else "#c53030" for d in diff_att]
bars = ax2.bar([str(int(v)) for v in nom], diff_att, width=0.52, color=colors, alpha=0.85, edgecolor="#222222", lw=0.7)
ax2.axhline(0, color="#333333", lw=1.0)
for bar, d in zip(bars, diff_att):
    va = "bottom" if d >= 0 else "top"
    offset = 0.04 if d >= 0 else -0.05
    ax2.text(bar.get_x() + bar.get_width() / 2, d + offset, f"{d:+.2f}", ha="center", va=va, fontsize=8.5)
ax2.set_ylim(-1.05, 0.90)
ax2.set_xlabel("固定衰减器挡位 / dB")
ax2.set_ylabel("损耗偏差 $\\Delta IL = IL - A_{\\mathrm{nom}}$ / dB")
ax2.set_title("(b) 各标称挡位的衰减偏差", fontsize=10)
ax2.grid(True, axis="y", linestyle=":", alpha=0.55)

fig.tight_layout()
fig.savefig(fig_dir / "01_fixed_attenuator.png", bbox_inches="tight")
plt.close(fig)

# 2. WDM dual-wavelength port selectivity & RL
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.8, 3.4), dpi=300)

labels = ["1550 nm\n(com→pass通带)", "1310 nm\n(com→reflect通带)"]
x = np.arange(len(labels))
w = 0.30
il_wdm = [loss_db(955.0, 815.0), loss_db(628.0, 505.0)]
is_wdm = [loss_db(955.0, 0.0002), loss_db(628.0, 0.0680)]

b1 = ax1.bar(x - w/2, il_wdm, width=w, color="#2b6cb0", label="通带插入损耗 $IL$")
b2 = ax1.bar(x + w/2, is_wdm, width=w, color="#dd6b20", label="异频端口隔离度 $IS$")
for b in b1:
    ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 1.2, f"{b.get_height():.2f} dB", ha="center", fontsize=8.5)
for b in b2:
    ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 1.2, f"{b.get_height():.2f} dB", ha="center", fontsize=8.5)
ax1.set_xticks(x)
ax1.set_xticklabels(labels)
ax1.set_ylim(0, 78)
ax1.set_ylabel("损耗 / 隔离度 (dB)")
ax1.set_title("(a) 双波长通带插损与信道隔离度", fontsize=10)
ax1.grid(True, axis="y", linestyle=":", alpha=0.55)
ax1.legend(loc="upper right", frameon=True, fontsize=8.5)

rl_labels = ["隔离器\n(1550 nm)", "WDM\n(1550 nm)", "WDM\n(1310 nm)"]
rl_vals = [loss_db(802.0, 0.0005), loss_db(805.0, 0.0628), loss_db(0.43, 0.0002)]
b3 = ax2.bar(rl_labels, rl_vals, width=0.45, color=["#2f855a", "#3182ce", "#805ad5"], alpha=0.88, edgecolor="#222222", lw=0.7)
for b in b3:
    ax2.text(b.get_x() + b.get_width()/2, b.get_height() + 1.2, f"{b.get_height():.2f} dB", ha="center", fontsize=8.5)
ax2.set_ylim(0, 72)
ax2.set_ylabel("回波损耗 $RL$ / dB")
ax2.set_title("(b) 环形器法测得的器件回波损耗", fontsize=10)
ax2.grid(True, axis="y", linestyle=":", alpha=0.55)

fig.tight_layout()
fig.savefig(fig_dir / "02_wdm_and_rl.png", bbox_inches="tight")
plt.close(fig)

print("Charts generated successfully.")
