from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "Arial", "SimHei"],
    "axes.unicode_minus": False,
    "axes.linewidth": 0.8,
    "axes.labelsize": 10,
    "axes.titlesize": 10.5,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "xtick.major.size": 3,
    "ytick.major.size": 3,
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "legend.fontsize": 9,
    "legend.frameon": False,
    "figure.dpi": 120,
    "savefig.dpi": 600,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
})

COLOR_A = "#E64B35"
COLOR_B = "#3C5488"
COLOR_REF = "#8491B4"

A_LABELS = np.array([1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1])
A_PROBS = np.array([0.95, 0.91, 0.80, 0.75, 0.63, 0.58, 0.53, 0.51, 0.49, 0.48,
                    0.47, 0.46, 0.43, 0.42, 0.35, 0.31, 0.29, 0.20, 0.12, 0.06])
B_LABELS = np.array([1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0])
B_PROBS = np.array([0.90, 0.85, 0.80, 0.75, 0.70, 0.66, 0.62, 0.55, 0.52, 0.49,
                    0.48, 0.45, 0.41, 0.38, 0.35, 0.31, 0.25, 0.20, 0.09, 0.02])

OUT_FIG = Path(__file__).with_name("PR曲线.png")


def pr_points(labels, probs):
    order = np.argsort(-probs, kind="stable")
    labels = labels[order]
    n_pos = int(labels.sum())
    precisions = [0.0] * (len(labels) + 1)
    recalls = [0.0] * (len(labels) + 1)
    precisions[0] = 1.0
    tp = 0
    for k in range(1, len(labels) + 1):
        tp += int(labels[k - 1])
        precisions[k] = tp / k
        recalls[k] = tp / n_pos
    return np.array(precisions), np.array(recalls)


def find_bep(precisions, recalls):
    diff = precisions - recalls
    for i in range(len(diff) - 1):
        if abs(diff[i]) < 1e-12:
            return precisions[i], recalls[i]
        if diff[i] * diff[i + 1] < 0:
            t = diff[i] / (diff[i] - diff[i + 1])
            p = precisions[i] + t * (precisions[i + 1] - precisions[i])
            r = recalls[i] + t * (recalls[i + 1] - recalls[i])
            return p, r
    if abs(diff[-1]) < 1e-12:
        return precisions[-1], recalls[-1]
    return None


def f1_score(p, r):
    return 2 * p * r / (p + r)


def print_table(name, precisions, recalls):
    print(f"\n{name} 的 P-R 数据（阈值从高到低扫描，前 k 个判为正例）")
    print("| k | TP | P | R |")
    print("|---|---|---|---|")
    for k in range(1, len(precisions)):
        print(f"| {k} | {round(precisions[k] * k)} | {precisions[k]:.4f} | {recalls[k]:.4f} |")


def main():
    p_a, r_a = pr_points(A_LABELS, A_PROBS)
    p_b, r_b = pr_points(B_LABELS, B_PROBS)

    bep_a = find_bep(p_a, r_a)
    bep_b = find_bep(p_b, r_b)
    f1_a = f1_score(*bep_a)
    f1_b = f1_score(*bep_b)

    print_table("分类器 A", p_a, r_a)
    print_table("分类器 B", p_b, r_b)
    print(f"\n分类器 A：{len(A_LABELS)} 个样本，其中正例 {int(A_LABELS.sum())} 个")
    print(f"分类器 B：{len(B_LABELS)} 个样本，其中正例 {int(B_LABELS.sum())} 个")
    print(f"\nBEP_A: P = {bep_a[0]:.4f}, R = {bep_a[1]:.4f}, F1_A = {f1_a:.4f}")
    print(f"BEP_B: P = {bep_b[0]:.4f}, R = {bep_b[1]:.4f}, F1_B = {f1_b:.4f}")

    fig, ax = plt.subplots(figsize=(4.8, 4.0))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.set_axisbelow(True)
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.yaxis.set_major_locator(MultipleLocator(0.2))

    ax.plot(r_a, p_a, "o-", color=COLOR_A, markersize=4, markeredgewidth=0.6,
            markeredgecolor="white", linewidth=1.2, label="分类器 A")
    ax.plot(r_b, p_b, "s-", color=COLOR_B, markersize=4, markeredgewidth=0.6,
            markeredgecolor="white", linewidth=1.2, label="分类器 B")
    ax.plot([0, 1], [0, 1], "--", color=COLOR_REF, linewidth=0.9, label="P = R 参考线")
    ax.scatter([bep_a[1]], [bep_a[0]], marker="*", s=140, color=COLOR_A,
               edgecolors="black", linewidths=0.5, zorder=5)
    ax.scatter([bep_b[1]], [bep_b[0]], marker="*", s=140, color=COLOR_B,
               edgecolors="black", linewidths=0.5, zorder=5)
    ax.annotate(f"BEP_A = ({bep_a[0]:.2f}, {bep_a[1]:.2f})",
                xy=(bep_a[1], bep_a[0]), xytext=(0.47, 0.33),
                fontsize=9, color=COLOR_A,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.2),
                arrowprops=dict(arrowstyle="-", color=COLOR_A, lw=0.8,
                                shrinkA=0, shrinkB=3))
    ax.annotate(f"BEP_B = ({bep_b[0]:.2f}, {bep_b[1]:.2f})",
                xy=(bep_b[1], bep_b[0]), xytext=(0.56, 0.945),
                fontsize=9, color=COLOR_B,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.2),
                arrowprops=dict(arrowstyle="-", color=COLOR_B, lw=0.8,
                                shrinkA=0, shrinkB=3))
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.02, 1.06)
    ax.set_xlabel("查全率 R")
    ax.set_ylabel("查准率 P")
    ax.set_title("分类器 A 与 B 的 P-R 曲线", pad=8)
    ax.legend(loc="lower right", handlelength=1.6, borderaxespad=0.4)
    fig.savefig(OUT_FIG)
    print(f"\n图已保存到：{OUT_FIG}")


if __name__ == "__main__":
    main()
