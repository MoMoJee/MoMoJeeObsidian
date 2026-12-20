# 原始文献文件

本批次已接收 18 份 PDF，均保留在本目录作为不可改写的原始文件。文件名中的 `ref_id` 用于匹配文献清单、证据矩阵与 MinerU 解析输出。

- 解析日期：2026-09-13
- 解析命令：`mineru-downloader data/raw --cli --no-proxy --batch-size 18 --poll-interval 10 --timeout 1800`
- 解析结果：18/18 成功；Markdown 与被引用图片已整理至 `data/processed/<ref_id__short-title>/`。
- 来源核验：每篇 PDF 已在 `data/reference_manifest.csv` 记录题名、DOI 与文件名；P0-08 已按用户提供的正确 PDF 更正题名和 DOI。
