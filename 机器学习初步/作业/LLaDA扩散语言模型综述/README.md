# LLaDA 扩散语言模型综述

本项目为机器学习课程综述，研究对象是中国人民大学与蚂蚁集团提出的 LLaDA。当前版本依据 Nature 写作技能重组论证，回应 5W1H，正文约 2900 字，含 24 张原文图件及 66 篇实际引用。正文图 1–10，附录图 11–24。参考文献、图注和附录说明单独统计。

## 当前文稿与阅读入口

- `manuscript/review_draft.md`：带连续引用编号的可读稿。
- `manuscript/review_build.pdf`：本轮重新编译并逐页复核的 PDF。
- `manuscript/review_source.md`：唯一正文源文件，引用采用 `[@key]`。
- `manuscript/review.tex`：同源生成的 XeLaTeX 文稿。
- `docs/本轮修订方案与证据核验.md`：5W1H 对应、论证安排、术语与证据纠错。
- `logs/本轮交付检查.md`：篇幅、图件、引用、文风和版面检查。
- `logs/before_revision_20261026/`：本轮修改前的稿件与相关记录。

## 全文论证安排

1. 扩散语言建模的发展背景与研究团队。
2. 自回归生成的约束与 LLaDA 的创新定位。
3. 随机掩码训练与反向文本生成机制。
4. 大规模训练的实验证据与典型应用。
5. 双向去噪的计算代价与适用条件。
6. 算法创新的研究意义与后续发展问题。

## 文献与图件资料

`data/reading_notes/` 保留 172 份阅读卡，`data/selection.csv` 和 `manuscript/references.bib` 保留 99 项候选题录。当前被引的 66 篇见 `docs/引用编号.md`。`data/figure_manifest.csv` 与 `docs/图件清单.md` 记录 24 张图件，已核对图像内容与原文子图编号。

## 同源生成与编译

```text
manuscript/review_source.md + manuscript/references.bib
    → python src/build_manuscript.py
    → review_draft.md + review.tex
    → latexmk -xelatex -interaction=nonstopmode -halt-on-error -jobname=review_build review.tex
```

编译命令在 `manuscript/` 内运行。题录重新生成采用 `src/build_refs_selection.py`，其读取 `data/bib_corrections.json` 保留本轮正式书目信息修正。
