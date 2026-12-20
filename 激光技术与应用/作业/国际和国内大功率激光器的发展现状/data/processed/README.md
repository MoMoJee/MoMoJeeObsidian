# MinerU 处理结果

2026-09-13 对 `data/raw/` 中 18 份 PDF 执行 MinerU 解析，18 份均成功。

- 每份文献的正文位于 `<ref_id__short-title>/fulltext.md`。
- Markdown 引用的图片与其正文同目录的 `images/` 中，已检查 199 个引用均可解析。
- 未被 Markdown 引用的 256 个解析附件保留于 `_mineru_unreferenced_assets/images/`，以便复核。
- 原始 PDF 不作修改，始终保留于 `data/raw/`。
