# 证据矩阵使用说明

`data/evidence_matrix.csv` 是正文修改前的唯一证据入口。每条关键判断占一行，至少填入：

- `ref_id`：对应 `data/reference_manifest.csv` 和文献需求单。
- `source_locator`：PDF 页码、章节、图号、表号或官方网页标题。
- `evidence_type`：原始实验、理论分析、综述归纳、官方报告或白皮书。
- `measurement_condition`：波长、脉宽、重复频率、平均功率、光束质量定义、运行时间等。
- `verification_status`：`pending`、`metadata_checked`、`fulltext_checked`、`rejected`。

只有 `fulltext_checked` 的记录可以支持定稿中的具体数值；`metadata_checked` 可支持题名、作者、年份和研究方向；`pending` 只用于工作稿中的待核验标记。
