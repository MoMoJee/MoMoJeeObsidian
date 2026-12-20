# 国际和国内大功率激光器的发展现状

本项目围绕“大功率激光器的技术路线、性能边界、产业化进展与国内外研究重点”开展文献综述。项目同时保存检索记录、来源元数据、数据处理脚本、图件和 XeLaTeX 稿件。

## 当前交付

- `docs/PLAN.md`：阶段计划、检索策略和验收条件。
- `docs/环境与工具链.md`：XeLaTeX、Python、uv 与 MinerU 解析流程。
- `docs/写作与证据规范.md`：从 BELP skill 提炼的项目级规范。
- `docs/文献检索记录.md`：浏览器状态、候选文献和待核验 DOI。
- `docs/文献需求单.md`：一次性 DOI、元信息、检索题名和 PDF 需求清单。
- `docs/文献回传模板.md`：用户交付 PDF/元信息后的文件格式和处理顺序。
- `data/reference_manifest.csv`、`data/evidence_matrix.csv`：文献入库与证据矩阵模板。
- `docs/index.md`：项目导航与状态索引。
- `manuscript/review_draft.md`：综述正文（Markdown 主稿）。
- `manuscript/review.tex`、`manuscript/references.bib`：XeLaTeX 版本及参考文献。
- `manuscript/review.pdf`：已编译并检查的 14 页 PDF 综述稿（11 图 2 表）。
- `src/make_figures.py`、`src/plot_style.py`：图 1 的生成脚本与统一绘图样式。
- `src/collect_source_figures.py`：从 `data/processed/` 挑选来源论文插图并统一命名，来源写入 `docs/图件来源映射.csv`。
- `src/inventory_source_figures.py`：列出 MinerU 解析结果中的插图文件名、像素尺寸与图题，供选图使用。
- `src/check_source_figures.py`：统计来源插图的像素尺寸与灰度分布，用于排除空白或损坏的裁剪图。
- `src/check_pdf_layout.py`：渲染 PDF、检查页边距并输出字符化版面预览。
- `docs/图件清单.md`：图件内容、来源图号、使用限制和检查记录。
- `data/evidence_matrix.csv`：18 条页码级证据，含测试条件与核验状态。

## 研究范围

“大功率”按应用场景分层讨论：连续波和准连续波工业激光器、脉冲高能激光器、超快高峰值功率系统。比较维度包括平均功率、峰值功率、光束质量、壁插效率、热管理、可靠性、可维护性、光束合成和系统规模。所有数值必须绑定到原始论文、官方报告或制造商技术白皮书。

## 项目状态

当前为 `v0.6` 图文配图定稿阶段。18 份用户提供的 PDF 已完成 MinerU 解析，另有 3 份官方装置资料以页面摘要归档；证据矩阵登记 15 条全文证据与 3 条官方页面证据。正文形成 11 张图、2 张表和 14 页 PDF：图 1 由本项目绘制，图 2 至图 11 取自参考文献的原始论文插图，均在图题中标注来源文献与原始图号。全部页面通过页边距检查，编译日志无 Overfull、Underfull 与未定义引用。

## Git 管理

本目录已初始化独立 Git 仓库。建议跟踪 `docs/`、`src/`、`data/processed/`、`figures/`、`manuscript/` 和 `logs/`；原始 PDF 放入 `data/raw/`，大文件可用 Git LFS。`.venv/`、编译临时文件和本地缓存不纳入版本控制。


