# 项目索引

| 路径 | 用途 | 状态 |
|---|---|---|
| [README](../README.md) | 项目目标、范围、交付清单与 Git 管理 | v0.6 |
| [PLAN](PLAN.md) | 阶段计划、阶段门和交付条件 | 已更新 |
| [环境与工具链](环境与工具链.md) | Python/uv/XeLaTeX/MinerU 流程 | 已建立 |
| [写作与证据规范](写作与证据规范.md) | 项目级写作、引用与图件规则 | 已更新 |
| [文献检索记录](文献检索记录.md) | 文献接收、解析状态与题录勘误 | 已更新 |
| [文献需求单](文献需求单.md) | 一次性 PDF/元信息需求 | v0.2 |
| [文献回传模板](文献回传模板.md) | 用户交付 PDF/元信息格式 | 已归档 |
| [MinerU 运行记录](MinerU运行记录.md) | PDF 转 Markdown 实测记录 | 已成功 |

## 稿件与图件

| 路径 | 用途 | 状态 |
|---|---|---|
| [综述正文](../manuscript/review_draft.md) | 中文综述 Markdown 主稿 | v0.6，11 图 2 表 |
| [XeLaTeX 源文件](../manuscript/review.tex) | 排版源文件 | v0.6 |
| [论文 PDF](../manuscript/review.pdf) | XeLaTeX 编译结果 | 14 页，已通过版面检查 |
| [参考文献](../manuscript/references.bib) | BibTeX 题录 | 21 条 |
| [图件清单](图件清单.md) | 图件内容、来源图号与检查记录 | 11 张图 |
| [图件来源映射](图件来源映射.csv) | 每张来源插图的文献编号与 MinerU 原始文件 | 17 行 |
| [自绘图件脚本](../src/make_figures.py) | 生成图 1 | 保留 |
| [来源插图脚本](../src/collect_source_figures.py) | 复制并命名来源论文插图 | 保留 |
| [插图清点脚本](../src/inventory_source_figures.py) | 列出 MinerU 插图、尺寸与图题 | 保留 |
| [插图检查脚本](../src/check_source_figures.py) | 统计来源插图尺寸与灰度分布 | 保留 |
| [排版检查脚本](../src/check_pdf_layout.py) | 渲染 PDF 并检查页边距 | 保留 |

## 数据与记录

| 路径 | 用途 | 状态 |
|---|---|---|
| [参考文献清单](../data/reference_manifest.csv) | 文献入库与核验状态 | 28 条，18 条已核验 |
| [证据矩阵](../data/evidence_matrix.csv) | 关键判断与来源定位 | 18 条证据 |
| [结构与待补证据](../notes/结构与待补证据.md) | 综述结构与证据缺口 | 已更新 |
| [CHANGELOG](CHANGELOG.md) | 变更记录 | 已更新 |
| [文稿复读记录](../logs/文稿复读记录.md) | 逐句复读与排版检查 | 已更新 |
| `data/raw/` | 用户提供的 PDF 与官方资料摘要 | 21 份 |
| `data/processed/` | MinerU 解析全文与图片 | 18 份 |
| `figures/` | 图件（图 1 三种格式 + 17 张来源插图） | 20 个文件 |
