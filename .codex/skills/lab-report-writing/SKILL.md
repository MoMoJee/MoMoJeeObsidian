---
name: lab-report-writing
description: Use when writing a Chinese physics, optics, or electronics lab report from local experiment materials, generating a XeLaTeX source file, extracting data from images, inserting figures, answering thinking questions, and compiling a GB/T 7713.1 style PDF.
---

# Lab Report Writing

Use this skill for full experiment reports.

## 正文写作硬性规范

- 实验数据、现象与分析只写实际做过的操作、测得的数据、观察到的现象，以及对这些结果的物理解释。直接写事实，例如“竖直狭缝置于频谱面后，字像内以横纹为主”，接着解释狭缝选通的频率方向。严禁列举没做的项目、没记录的参数、没找到的材料、不能做的计算，也不写材料来源、采集或核查过程、空表、签字缺项、证据范围、适用边界等交代。没有实测支撑的结果直接省略，绝不补造数值或现象。误差分析只解释已出现的具体偏差或现象。
- 图片就近放在相应操作、数据或现象旁，与对应分析排在同页或连续位置。图题写明实验对象与状态。课程模板设有“实验过程照片”栏目时，也把照片并入对应小节。严禁集中罗列结果照片，或将同一观察在表、图题和正文反复复述。
- 把笔记中的实验心得写进对应操作和分析，说明调节了什么、凭什么判断调到位、画面如何变化。严禁单设“实验心得”一节，严禁在正文里写“据现场笔记”等来源说明。
- 报告严禁写“参考资料”“参考文献”或以脚注、尾注另列来源。讲义和笔记用于准备，正文直接呈现实验内容。
- 交付前从读者视角通读，逐段删去缺项说明、免责句、边界说明、空泛过渡和重复内容；逐页核对图文是否对应。

## Required Inputs

- Experiment name.
- Work directory. All reading and writing for the report must stay inside this directory.

## Workflow

1. Explore only the work directory and list relevant files.
2. Locate the experiment manual or handout: `.pdf`, `.md`, `.docx`, `.txt`, or similar files with names like `讲义`, `实验`, `指导`, `手册`, `说明`.
3. Collect image resources from common folders: `image`, `images`, `pictures`, `图片`, `figures`, `data`, `photo`.
4. Read the manual fully before writing. If the manual cannot be read directly, convert or ask before continuing.
5. Inspect images that contain data, apparatus, optical paths, waveforms, signatures, or phenomena.
6. Classify images:
   - Data screenshots without signature: extract to LaTeX tables, do not insert as images.
   - Signed raw data records: extract tables and also attach original image in appendix.
   - Apparatus/path/result figures: number and place beside the operation, observation, or analysis they illustrate.
7. Create a XeLaTeX report in the work directory.
8. Compile twice with `xelatex -interaction=nonstopmode`.
9. If compile fails, read the `.log`, fix `! ` errors, and retry up to 3 rounds.

## Required Sections

Include these unless the manual clearly requires a better structure:

- 实验目的
- 实验原理
- 实验仪器
- 实验步骤
- 实验数据与处理
- 实验结果与分析
- 误差分析（解释已观察到的偏差，可并入对应结果）
- 实验结论
- 思考题, only if the handout contains thinking/discussion questions
- 原始数据记录 appendix, only if signed raw data images exist

## Typesetting Rules

- Use XeLaTeX, `ctex`, Times New Roman for English/numbers, 1.5 line spacing.
- Use three-line tables with `booktabs`.
- Number figures/tables by section, such as `图2-3` and `表2-3`.
- Check wide tables proactively. Use shorter headers, `makecell`, `adjustbox`, `resizebox`, landscape pages, or split tables as needed.
- Insert figures with relative paths from the `.tex` file.
