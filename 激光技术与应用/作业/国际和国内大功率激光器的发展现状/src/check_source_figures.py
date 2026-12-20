"""检查 figures/ 下来源插图的尺寸与灰度分布，用于排除空白或损坏的裁剪图。

运行：
    uv run python src/check_source_figures.py

判读方式：照片类面板的灰度均值较低、暗像素占比较高；曲线图与结构示意图的
灰度均值接近纸张白度，暗像素占比低。若某项统计明显偏离对应类型，需要回到
data/processed/ 核对裁剪是否完整。
"""

from pathlib import Path

from PIL import Image, ImageStat

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    paths = sorted((ROOT / "figures").glob("*.jpg"))
    for path in paths:
        with Image.open(path) as handle:
            image = handle.convert("L")
            stat = ImageStat.Stat(image)
            histogram = image.histogram()
            dark = sum(histogram[:235]) / sum(histogram)
            print(
                f"{path.name:38s} {handle.width:5d}x{handle.height:<5d} "
                f"mean={stat.mean[0]:6.1f} std={stat.stddev[0]:6.1f} dark_frac={dark:.3f}"
            )
    print(f"checked {len(paths)} files")


if __name__ == "__main__":
    main()
