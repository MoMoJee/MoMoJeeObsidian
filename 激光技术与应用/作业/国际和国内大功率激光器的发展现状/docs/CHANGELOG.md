# CHANGELOG

## 2026-09-13

- 建立综述项目目录和独立 Git 仓库。
- 使用 uv 创建 Python 3.11 虚拟环境，写入 `pyproject.toml`。
- 从 `D:\PROJECTS\BELP\.codex\skills` 导入 academic-research-suite、academic-paper、academic-paper-reviewer、nature-writing、nature-reviewer、research-writing-skill、scibox-figure、scibox-diagram、jupyter-notebook。
- 创建项目 README、index、PLAN、环境与工具链、写作与证据规范、文献检索记录。
- 完成综述 Markdown 初稿和 XeLaTeX 初稿。
- 浏览器检索因 Codex 浏览器认证方式不可用暂停；后续已确认 mineru-downloader 命令可用。

- 追加导入 anti-defensive-writing、supervisor-research、paper-polish。

- 更正 MinerU 记录：确认 mineru-downloader 命令可用，补充 CLI 参数和实际路径。

- 复核浏览器入口：Codex 内置浏览器和 Chrome 均因运行时认证/连接错误不可读；未使用脚本网络接口替代。

- 将文献检索职责移交用户，新增完整文献需求单、reference_manifest.csv 和职责边界。

- 新增证据矩阵、结构与待补证据、文献回传模板；README 改为用户负责检索下载。

- 更新文献检索记录：后续由用户获取文献，本项目只负责接收、解析和核验。

- 接收并核验 18 份用户提供的 PDF；更正 P0-06、P0-07、P0-08、P0-09、P0-10、P1-01、P1-04 题录中的原始错误或不完整字段。
- 使用 `mineru-downloader --cli --no-proxy` 完成 18/18 份全文解析；将 Markdown、图片和未引用附件归档至 `data/processed/`。
- 将证据矩阵扩充为 15 条带页码、条件和核验状态的关键证据；重写中英文题录库并更新综述 Markdown、XeLaTeX 稿。
- 编译得到 6 页 A4 PDF，并逐页渲染检查，确认引用、表格、中文字体与页面边界正常。

## 2026-09-13（第二轮）

- 复核证据矩阵中全部数值，逐条与 MinerU 解析全文比对，确认 36 kW、4.4 W/68%、3.8 GW/2.2 mJ、1.92 MJ/1.37 MJ/0.72/5.8、180 kJ/60 TW、2.04 kW/69.5%、12.94 kW/86.3%、5.09 kW/89 GHz/19.6 dB 等指标均可回溯到原文。
- 新增 `src/plot_technology_map.py`（技术路线框图）与 `src/plot_verified_metrics.py`（已核验功率指标对比），输出 PNG 与 PDF 两套图件。
- 将 NIF、ELI 和 SULF 官方资料纳入正文：新增 3.2 国际拍瓦装置布局、4.2 超强超短激光装置两节，参考文献增至 21 条。
- 新增 `src/check_pdf_layout.py`，渲染 PDF 后自动检查页边距并支持字符化版面预览。
- 表格改为左对齐列，消除 Overfull/Underfull 警告；重新编译得到 8 页 PDF。

## 2026-09-13（第三轮：综述重写）

- 按 `scibox-figure` 规范重建图件体系：先确定版心宽度 160 mm 与字号 8–9 pt，再由 `src/make_figures.py` 统一导出 PDF、SVG 与 600 dpi PNG，共 7 张图。
- 新增图 1 比较框架、图 2 光纤结构与限制因素、图 3 功率与光束质量数据图、图 4 热管理路径对比、图 5 啁啾脉冲放大原理、图 6 国际国内里程碑时间线、图 7 瓶颈与技术手段映射。
- 在 `src/plot_style.py` 中加入文本外接矩形重叠检查，7 张图当前无超过 30% 面积的文字重叠。
- 按 `nature-writing` 的综述组织原则重写正文：由“范围—组织原则—分组综合—瓶颈与分歧—趋势—结论”替代原有的按文献罗列结构，正文增至 12 页。
- 补充文献 [13] 中记录的 SILEX-I 装置指标（286 TW、30 fs、0.15 Hz）与 [10] 中三组光束合成数据（35 W／M² 1.3、M² 1.14、104 W／M² 2.7）。
- 表 1 改为三组国内光纤实验的原始口径对照，表 2 保留任务视角的路线比较。
- 图 6 同时覆盖国际与国内里程碑，图 3 将三组国内数据与 36 kW 理论边界放在同一坐标系中比较。
- 旧版图件 `technology_routes.*` 与 `verified_metrics.*` 保留用于对照，已在 `docs/图件清单.md` 中标注为停用。

## 2026-09-13（第四轮：改用来源论文插图）

- 删除上一轮自绘的图 2 至图 7 以及旧版 `technology_routes`、`verified_metrics`，共 22 个图件文件，`src/make_figures.py` 精简为只生成图 1。
- 新增 `src/collect_source_figures.py`，从 `data/processed/` 挑选 17 张来源论文插图并统一命名，逐文件记录写入 `docs/图件来源映射.csv`。
- 新增 `src/inventory_source_figures.py`，用于列出 MinerU 解析结果中的插图文件名、像素尺寸与图题。
- 正文改用图文并茂的组织方式：图 1 保留比较框架，图 2 光纤放大器结构 [11]，图 3 功率演化 [11]，图 4 功率尺度限制 [4]，图 5 薄片激光器结构 [9]，图 6 惯性约束聚变靶 [1]，图 7 啁啾脉冲放大系统 [18]，图 8 光束合成 [7]，图 9 国际拍瓦装置 [3]，图 10 国内代表性装置 [21][3]，图 11 国内光纤激光器实验结果 [20][19][17]。
- 把 Markdown 主稿的引用编号改为与 BibTeX 字母序一致，使 Markdown 图题中的“文献 [n] 图 m”与编译后 PDF 的编号完全相同。
- 重写第 2 章各小节与第 3.3、4.1、4.3 节的图件引用文字；删除里程碑时间线图和瓶颈映射图对应的段落，第 3 章改为按应用领域直接展开。
- 每张来源图在图题中标注“图源：文献 [n] 图 m”，并在引言说明除图 1 外其余插图取自所列原始论文。
- 重新编译得到 14 页 PDF，共 11 图 2 表；日志无 Overfull、Underfull、未定义引用与缺失图片，14 页全部通过 `src/check_pdf_layout.py` 的边距检查。
- 更新 `README.md`、`docs/index.md`、`docs/PLAN.md`、`docs/写作与证据规范.md`、`docs/图件清单.md` 与 `logs/文稿复读记录.md`，删除已失效的 7 图表述。
- 把 MinerU 冒烟测试遗留的 `manuscript/review.md` 改写为指向 `manuscript/review_draft.md` 的说明文件，并在 `docs/MinerU运行记录.md` 中记录。

## 2026-09-13（第五轮：版面与引用样式修正）

- 摘要改用与正文相同的版心宽度：停用 `abstract` 环境，改为居中“摘要”标题加普通段落。此前 `abstract` 环境按引用块排版，左右各缩进约 4 cm，摘要与正文的横向边界不一致。
- 删除参考文献中全部中文注解：`references.bib` 中三条官方装置页面的 `note` 字段（访问日期、参数口径提示）整条移除；Markdown 主稿的对应条目同步改为纯英文题录。
- `hyperref` 的 `citecolor` 与 `urlcolor` 由蓝色改为黑色，正文引用标注和参考文献链接统一为黑色。
- `natbib` 启用 `super` 选项，正文引用改为右上角标形式，不再使用方括号。
- 复核：14 页 PDF 无 Overfull、Underfull 与未定义引用；摘要行宽 66.6–528.7 pt，与正文版心一致；参考文献页面渲染后无蓝色像素；正文引用标记的行高小于正文字高，确认为上标。编译期间 `manuscript/review.pdf` 被预览进程占用，改用 `tmp/build/` 镜像目录完成编译后再同步，并随后在 `manuscript/` 内重新完整编译一次。
