from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "images"


plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Microsoft YaHei", "SimHei", "DejaVu Sans"],
        "axes.unicode_minus": False,
        "mathtext.fontset": "dejavusans",
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.grid": True,
        "grid.alpha": 0.22,
        "grid.linewidth": 0.7,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


BLUE = "#2563EB"
ORANGE = "#EA580C"
GREEN = "#059669"
PURPLE = "#7C3AED"


def prepare_axis(ax, xlim, ylim, xlabel="x", ylabel="函数值"):
    ax.axhline(0, color="#303030", linewidth=0.9)
    ax.axvline(0, color="#303030", linewidth=0.9)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def draw_rect(ax, left, right, height=1.0, color=BLUE, linewidth=2.2):
    ax.plot(
        [left, left, right, right],
        [0, height, height, 0],
        color=color,
        linewidth=linewidth,
    )


def draw_impulses(ax, positions, weights=None, color=BLUE):
    if weights is None:
        weights = np.ones(len(positions))
    for position, weight in zip(positions, weights):
        ax.annotate(
            "",
            xy=(position, weight),
            xytext=(position, 0),
            arrowprops={"arrowstyle": "-|>", "lw": 2.0, "color": color},
        )
        ax.text(position, weight + 0.08, "1", ha="center", va="bottom", color=color)


def save(fig, filename):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / filename
    fig.savefig(path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(path)


def plot_1_1():
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.6), constrained_layout=True)

    ax = axes[0, 0]
    prepare_axis(ax, (-3.2, 3.2), (-0.25, 1.35))
    draw_rect(ax, -2.5, -1.5)
    draw_rect(ax, 1.5, 2.5)
    ax.set_title(r"(1) $f(x)$")
    ax.set_xticks([-2.5, -2, -1.5, 0, 1.5, 2, 2.5])

    ax = axes[0, 1]
    prepare_axis(ax, (-3.2, 3.2), (-1.35, 1.35))
    draw_rect(ax, -2.5, -1.5, -1, ORANGE)
    draw_rect(ax, 1.5, 2.5, 1, BLUE)
    ax.set_title(r"(2) $f(x)\operatorname{sgn}(x)$")
    ax.set_xticks([-2.5, -2, -1.5, 0, 1.5, 2, 2.5])

    ax = axes[1, 0]
    prepare_axis(ax, (-6, 6), (-0.25, 1.35))
    draw_rect(ax, -5, -3)
    draw_rect(ax, 3, 5)
    ax.set_title(r"(3) $f(x/2)$")
    ax.set_xticks([-5, -4, -3, 0, 3, 4, 5])

    ax = axes[1, 1]
    prepare_axis(ax, (-1.5, 2.5), (-0.25, 1.35))
    draw_rect(ax, -0.75, -0.25)
    draw_rect(ax, 1.25, 1.75)
    ax.set_title(r"(4) $f(2x-1)$")
    ax.set_xticks([-0.75, -0.5, -0.25, 0, 1.25, 1.5, 1.75])
    ax.tick_params(axis="x", labelrotation=30, labelsize=8)

    fig.suptitle("习题 1.1  函数平移、伸缩与变号", fontsize=15)
    save(fig, "1.1-functions.png")


def plot_1_2():
    tau = np.linspace(-1.25, 1.25, 1200)
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 3.8), constrained_layout=True)

    ax = axes[0]
    prepare_axis(ax, (-1.25, 1.25), (-0.2, 1.3), xlabel=r"$f_0x$", ylabel=r"$|f|^2/A^2$")
    ax.plot(tau, np.ones_like(tau), color=BLUE, linewidth=2.2)
    ax.set_title(r"(1) $|f(x)|^2=A^2$")

    ax = axes[1]
    prepare_axis(ax, (-1.25, 1.25), (-2.5, 2.5), xlabel=r"$f_0x$", ylabel=r"$(f+f^*)/A$")
    ax.plot(tau, 2 * np.cos(2 * np.pi * tau), color=ORANGE, linewidth=2.2)
    ax.set_title(r"(2) $2A\cos(2\pi f_0x)$")

    ax = axes[2]
    prepare_axis(ax, (-1.25, 1.25), (-0.4, 4.5), xlabel=r"$f_0x$", ylabel=r"$|f+f^*|^2/A^2$")
    ax.plot(tau, 4 * np.cos(2 * np.pi * tau) ** 2, color=GREEN, linewidth=2.2)
    ax.set_title(r"(3) $4A^2\cos^2(2\pi f_0x)$")

    fig.suptitle("习题 1.2  归一化函数图形", fontsize=15)
    save(fig, "1.2-functions.png")


def plot_1_3():
    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)

    ax = axes[0, 0]
    prepare_axis(ax, (-2.7, 2.7), (-0.25, 1.35))
    draw_rect(ax, -2, -1)
    draw_rect(ax, 1, 2)
    ax.set_title(r"(1) $\operatorname{rect}(x/4)-\operatorname{rect}(x/2)$")
    ax.set_xticks([-2, -1, 0, 1, 2])

    x = np.linspace(-2.5, 2.5, 1200)
    g = np.where(np.abs(x) <= 1, 1, np.where(np.abs(x) <= 2, 2 - np.abs(x), 0))
    ax = axes[0, 1]
    prepare_axis(ax, (-2.5, 2.5), (-0.25, 1.35))
    ax.plot(x, g, color=ORANGE, linewidth=2.2)
    ax.set_title(r"(2) $2\Lambda(x/2)-\Lambda(x)$")
    ax.set_xticks([-2, -1, 0, 1, 2])

    h = np.where(np.abs(x) <= 1, np.abs(x), np.where(np.abs(x) <= 2, 2 - np.abs(x), 0))
    ax = axes[1, 0]
    prepare_axis(ax, (-2.5, 2.5), (-0.25, 1.35))
    ax.plot(x, h, color=GREEN, linewidth=2.2)
    ax.set_title(r"(3) $2\Lambda(x/2)-2\Lambda(x)$")
    ax.set_xticks([-2, -1, 0, 1, 2])

    ax = axes[1, 1]
    prepare_axis(ax, (-1.5, 1.5), (-0.25, 1.35))
    ax.plot([-1.5, 0], [0, 0], color=PURPLE, linewidth=2.2)
    ax.plot([0, 1], [1, 0], color=PURPLE, linewidth=2.2)
    ax.plot([1, 1.5], [0, 0], color=PURPLE, linewidth=2.2)
    ax.scatter([0], [1], s=45, facecolors="white", edgecolors=PURPLE, linewidths=1.8, zorder=5)
    ax.scatter([0], [0.5], s=42, color=PURPLE, zorder=6)
    ax.set_title(r"(4) $\Lambda(x)\operatorname{step}(x)$")
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([0, 0.5, 1])

    fig.suptitle("习题 1.3  分段函数图形", fontsize=15)
    save(fig, "1.3-functions.png")


def plot_1_4():
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8), constrained_layout=True)

    ax = axes[0]
    prepare_axis(ax, (-3.2, 3.2), (-0.15, 1.4), xlabel=r"$x/a$", ylabel="冲激权重")
    draw_impulses(ax, [-2, -1, 0, 1, 2])
    ax.set_title(r"(1) $f_1(x)$")
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3])

    ax = axes[1]
    prepare_axis(ax, (-2.2, 4.2), (-0.15, 1.4), xlabel=r"$x/a$", ylabel="冲激权重")
    draw_impulses(ax, [-1, 0, 1, 2, 3], color=ORANGE)
    ax.set_title(r"(2) $f_2(x)$")
    ax.set_xticks([-2, -1, 0, 1, 2, 3, 4])

    fig.suptitle("习题 1.4  矩形窗口筛选梳状脉冲列", fontsize=15)
    save(fig, "1.4-impulses.png")


def plot_1_6():
    fig, ax = plt.subplots(figsize=(8.6, 4.8), constrained_layout=True)
    prepare_axis(ax, (-2, 7), (-0.3, 3.6), ylabel=r"$g(x)=(f*h)(x)$")

    x0 = np.linspace(-2, -1, 80)
    x1 = np.linspace(-1, 2, 500)
    x2 = np.linspace(2, 3, 100)
    x3 = np.linspace(3, 6, 500)
    x4 = np.linspace(6, 7, 80)
    ax.plot(x0, np.zeros_like(x0), color=BLUE, linewidth=2.3)
    ax.plot(x1, (x1 + 1) ** 2 / 3, color=BLUE, linewidth=2.3)
    ax.plot(x2, np.full_like(x2, 3), color=BLUE, linewidth=2.3)
    ax.plot(x3, 3 - (x3 - 3) ** 2 / 3, color=BLUE, linewidth=2.3)
    ax.plot(x4, np.zeros_like(x4), color=BLUE, linewidth=2.3)
    ax.scatter([-1, 2, 3, 6], [0, 3, 3, 0], color=BLUE, s=32, zorder=5)
    ax.set_xticks([-1, 0, 1, 2, 3, 4, 5, 6])
    ax.set_yticks([0, 1, 2, 3])
    ax.set_title("习题 1.6  卷积结果")
    ax.text(0.2, 0.55, r"$g=(x+1)^2/3$", color=BLUE)
    ax.text(2.15, 3.15, r"$g=3$", color=BLUE)
    ax.text(3.7, 2.05, r"$g=3-(x-3)^2/3$", color=BLUE)
    save(fig, "1.6-convolution.png")


def plot_1_8():
    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)

    x = np.linspace(-1.5, 1.5, 700)
    y = np.maximum(1 - np.abs(x), 0)
    ax = axes[0, 0]
    prepare_axis(ax, (-1.5, 1.5), (-0.2, 1.3))
    ax.plot(x, y, color=BLUE, linewidth=2.2)
    ax.set_title(r"(1) $\operatorname{rect}(x)*\operatorname{rect}(x)=\Lambda(x)$")
    ax.set_xticks([-1, 0, 1])

    x = np.linspace(0.5, 3.5, 700)
    y = np.maximum(1 - np.abs(x - 2), 0)
    ax = axes[0, 1]
    prepare_axis(ax, (0.5, 3.5), (-0.2, 1.3))
    ax.plot(x, y, color=ORANGE, linewidth=2.2)
    ax.set_title(r"(2) $\Lambda(x-2)$")
    ax.set_xticks([1, 2, 3])

    ax = axes[1, 0]
    prepare_axis(ax, (-10, 10), (-0.2, 1.35))
    for center in range(-8, 9, 4):
        draw_rect(ax, center - 1, center + 1, color=GREEN)
    ax.set_title(r"(3) $\sum_n\operatorname{rect}[(x-4n)/2]$")
    ax.set_xticks([-8, -4, 0, 4, 8])

    ax = axes[1, 1]
    prepare_axis(ax, (-2, 4), (-0.3, 4.5))
    ax.plot([-2, 0], [0, 0], color=PURPLE, linewidth=2.2)
    ax.plot([0, 4], [0, 4], color=PURPLE, linewidth=2.2)
    ax.set_title(r"(4) $H(x)*H(x)=xH(x)$")
    ax.set_xticks([-2, 0, 1, 2, 3, 4])

    fig.suptitle("习题 1.8  四种典型卷积", fontsize=15)
    save(fig, "1.8-convolutions.png")


PLOTTERS = {
    "1.1": plot_1_1,
    "1.2": plot_1_2,
    "1.3": plot_1_3,
    "1.4": plot_1_4,
    "1.6": plot_1_6,
    "1.8": plot_1_8,
}


def main():
    parser = argparse.ArgumentParser(description="绘制信息光学习题一的函数图形")
    parser.add_argument("exercise", choices=[*PLOTTERS, "all"])
    args = parser.parse_args()

    if args.exercise == "all":
        for plotter in PLOTTERS.values():
            plotter()
    else:
        PLOTTERS[args.exercise]()


if __name__ == "__main__":
    main()
