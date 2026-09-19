---
name: scibox-figure
description: Use sci-box Matplotlib templates to select, preview or adapt scientific figure layouts for POFSS. Read the catalog first; previews use synthetic data and manuscript results require traceable measurements. Render with the project's uv environment and inspect exported images and final LaTeX layout.
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob
---

## BELP 项目适配（2026-09-12）

优先读取根目录 AGENTS.md、docs/POFSS/科研技能使用与维护.md 与
JournalArticleWriting-POFSS/论文行文与绘图规范.md。它们规定本项目的调用边界、
简体中文、自信且平实的写作、证据来源和 Matplotlib/XeLaTeX 工具链。
上游同一任务只采用所需阶段；用户已授权的工作直接完成，阶段确认不重复询问已有决策。
论文正文不输出任务清单、审查报告或自我贬低句；工作记录保留真实条件与证据缺项。
原始入口保存在 UPSTREAM_SKILL.md，来源与本地修改在 .codex/skill-sources.lock.json。

优先从 references/figure-catalog.md 选模板，使用 BELP 根目录下方命令。
模板直接运行仅生成模拟预览，必须使用 build/template-preview 路径。正式图在 Scripts 中改编，
替换成真实数据并按最终印刷宽度配置字号；必须查看导出图片和正文整页。
此版本有 11 个模板；用户列举的其他复杂图型按数据含义用 Matplotlib 实现。


# sci-box Figure Templates

Project installation: `.codex/skills/scibox-figure`. Read the template catalog and use the POFSS uv environment.

## Fast Path

1. Match the requested chart in `references/figure-catalog.md`.
2. From the BELP repository root, run the renderer with the template id:

```bash
uv run --project JournalArticleWriting-POFSS --locked python .codex/skills/scibox-figure/scripts/render_template.py paired-raincloud --project JournalArticleWriting-POFSS/build/template-preview/paired-raincloud
```

3. The renderer copies the bundled template script into `绘图复刻/scripts/`, runs it there, and writes outputs to `绘图复刻/outputs/`.
4. Return the generated PNG/PDF/SVG paths and the copied script path to the user.

Use `--list` to show supported ids:

```bash
uv run --project JournalArticleWriting-POFSS --locked python .codex/skills/scibox-figure/scripts/render_template.py --list
```

## Output Contract

- Work under the current workspace unless the user gives another path.
- Default project folder: `绘图复刻`.
- Script path: `绘图复刻/scripts/make_<template>.py`.
- Outputs: `绘图复刻/outputs/<template>_replica.png`, `.pdf`, `.svg`.
- Use the bundled scripts as the first choice; edit the copied workspace script only when the user requests customization.
- The bundled scripts use deterministic simulated data. Do not claim simulated values reproduce a source study exactly.

## Template Ids

- `multiclass-shap-combo`
- `paired-raincloud`
- `cv-roc-ci`
- `taylor-diagram`
- `correlation-pairgrid`
- `prediction-marginal-grid`
- `rf-tpe-surface`
- `grouped-corr-split-violin`
- `grouped-circular-heatmap`
- `urban-park-cooling-combo`
- `nature-chord-diagram`

## When Customizing

If the user asks for changes, copy/run the nearest template first, then edit the copied file in `绘图复刻/scripts/`. Preserve:

- `MPLCONFIGDIR` before importing matplotlib.
- deterministic seeds for simulated data.
- PNG/PDF/SVG export.
- readable labels, legends, and high-DPI output.

Use `references/plot-recipes.md` for implementation patterns.
