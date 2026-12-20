"""从 MinerU 解析结果中挑出综述使用的来源插图，复制到 figures/ 并统一命名。

运行：
    uv run python src/collect_source_figures.py

本脚本只做复制和改名，不改动像素内容。每个输出文件都记录对应的原始论文、
图号和 MinerU 图片文件名，写入 docs/图件来源映射.csv，供图题标注与后续核对。
"""

from __future__ import annotations

import csv
import shutil
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_ROOT = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR = PROJECT_ROOT / "figures"
MAPPING_CSV = PROJECT_ROOT / "docs" / "图件来源映射.csv"

# (输出文件名, 文献编号前缀, MinerU 图片文件名前缀, 原图题摘要, 参考文献编号)
SELECTION: list[tuple[str, str, str, str, str]] = [
    (
        "fig2_double_clad_amplifier.jpg",
        "P0-01",
        "427005e0",
        "Figure 2 双包层高功率光纤放大器结构示意",
        "[11]",
    ),
    (
        "fig3_fibre_power_growth.jpg",
        "P0-01",
        "462b2fe4",
        "Figure 1 近衍射极限光纤激光器平均输出功率的增长",
        "[11]",
    ),
    (
        "fig4_power_limits_contour.jpg",
        "P0-03",
        "b0f36385",
        "Fig. 1 六项物理功率限制的等值线图",
        "[4]",
    ),
    (
        "fig5_thin_disk_setup.jpg",
        "P0-06",
        "2f2e7570",
        "Fig. 4 二极管泵浦薄片激光器结构示意",
        "[9]",
    ),
    (
        "fig6_nif_target.jpg",
        "P1-01",
        "4306727b",
        "FIG. 1 NIF 间接驱动点火靶结构剖面",
        "[1]",
    ),
    (
        "fig7_cpa_system.jpg",
        "P0-04",
        "e0775c63",
        "Fig. 1 放大器与压缩系统配置",
        "[18]",
    ),
    (
        "fig8a_beam_combining_classes.jpg",
        "P0-10",
        "6e0f3344",
        "Fig. 1 光束合成的三大类别示意",
        "[7]",
    ),
    (
        "fig8b_beam_combining_power.jpg",
        "P0-10",
        "c4198ba9",
        "Fig. 7 合成输出功率与光束质量随驱动电流的变化",
        "[7]",
    ),
    (
        "fig9a_nova_compressor.jpg",
        "P1-04",
        "027b5aae",
        "Figure 1 NOVA 拍瓦脉冲压缩器内部",
        "[3]",
    ),
    (
        "fig9b_nif_target_chamber.jpg",
        "P1-04",
        "6171714d",
        "Figure 6 NIF 靶室内部",
        "[3]",
    ),
    (
        "fig9c_bella.jpg",
        "P1-04",
        "bb686188",
        "Figure 10 BELLA 高重复频率拍瓦装置",
        "[3]",
    ),
    (
        "fig10a_sgiii_layout.jpg",
        "P1-CN-02",
        "a1d1631a",
        "Fig. 1 神光 III 总体布局",
        "[21]",
    ),
    (
        "fig10b_sgiii_target.jpg",
        "P1-CN-02",
        "2911f0c4",
        "Fig. 2 神光 III 靶球与终端光学组件",
        "[21]",
    ),
    (
        "fig10c_siom_10pw.jpg",
        "P1-04",
        "6a2aaf6b",
        "Figure 11 上海光机所 10 PW 超强超短激光装置",
        "[3]",
    ),
    (
        "fig11a_mopa_1035nm_power.jpg",
        "P1-CN-04",
        "d47ce1af",
        "图 2(a) 1035 nm MOPA 输出功率与光光效率",
        "[20]",
    ),
    (
        "fig11b_13kw_amplifier_power.jpg",
        "P1-CN-05",
        "cb56fa41",
        "图 2(a) 13 kW 放大器输出功率与光光效率",
        "[19]",
    ),
    (
        "fig11c_5kw_lowna_power.jpg",
        "P2-CN-01",
        "4dec99c1",
        "图 3(a) 5 kW 低数值孔径光纤输出功率随泵浦功率的变化",
        "[17]",
    ),
]


def resolve(ref_prefix: str, stem: str) -> Path:
    folder = next(
        (path for path in sorted(PROCESSED_ROOT.iterdir()) if path.name.startswith(ref_prefix)),
        None,
    )
    if folder is None:
        raise SystemExit(f"未找到文献目录：{ref_prefix}")
    matches = sorted(
        path for path in (folder / "images").iterdir() if path.name.startswith(stem)
    )
    if not matches:
        raise SystemExit(f"未找到图片：{ref_prefix} / {stem}")
    return matches[0]


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, str]] = []
    for out_name, ref_prefix, stem, caption, citation in SELECTION:
        source = resolve(ref_prefix, stem)
        target = OUTPUT_DIR / out_name
        shutil.copyfile(source, target)
        rows.append(
            {
                "输出文件": f"figures/{out_name}",
                "参考文献": citation,
                "原始图号与内容": caption,
                "MinerU 来源": str(source.relative_to(PROJECT_ROOT)).replace("\\", "/"),
            }
        )
        print(f"figures/{out_name} <- {source.relative_to(PROJECT_ROOT)}")

    with MAPPING_CSV.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {MAPPING_CSV.relative_to(PROJECT_ROOT)} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
