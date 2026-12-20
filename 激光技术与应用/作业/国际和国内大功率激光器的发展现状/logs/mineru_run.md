# MinerU 运行记录

日期：2026-09-13

命令：

```powershell
"`nN`n" | mineru-downloader manuscript --cli --no-proxy --timeout 30
```

结果：扫描 1 个 PDF（`manuscript/review.pdf`），上传 1/1，解析 1/1，下载 1/1，状态 `OK`，输出 `manuscript/review.md`。命令从 `D:\TOOLS\bin\mineru-downloader.cmd` 调用底层 `mineru-downloader.exe`。本次运行未保存 ZIP/JSON；正式文献入库时应按 `ref_id` 保存解析目录和页码锚点。
