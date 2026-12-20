---
name: mineru
description: 优先用本机 mineru-downloader 将 PDF/Word/PPT/图片解析为结构化 Markdown，并抽取原文插图；公式保留为 LaTeX，表格保留结构，支持 OCR。适合论文批读、教材提取、扫描件识别等场景。
argument-hint: <目录或文件路径> [语言: en/ch/auto]
---

# MinerU 文档解析

通过 MinerU 将文档解析为 Markdown。批量处理论文时优先使用本机命令行工具，直接调 API 只作为后备。

## 本机运行（优先）

本机已安装命令行版，入口在 PATH：`mineru-downloader`（实际指向 `D:\TOOLS\bin\mineru-downloader.cmd`）。不要进入 `D:\PROJECTS\MinerUDownloader`，那是开发仓库，不是运行入口。

单篇解析：

```powershell
mineru-downloader "D:\path\to\paper_dir" --cli --language en --batch-size 1 --poll-interval 5
```

操作约定：

- 一个目录只放一篇 PDF，输出落在同目录：`<论文名>.md` 和 `images\`。每篇单独建目录，图片不会互相覆盖。
- 交互提示用空行回答：选择文件回车（全选）、是否修改选项回车（N）、确认开始回车（Y）、结束回车。脚本化时把若干空行写入输入文件再重定向。
- 不要加 `--token`。工具从自己的配置文件读 token；环境变量 `MINERU_TOKEN` 可能是过期值，传入后会覆盖有效配置并返回 401。
- 串行执行，每次 1 篇。工具内部逐批提交；同一 token 短时间内反复起停会被接口限流（429）。开新批次前先确认没有残留的 `mineru-downloader` 进程，遇 429 等 60–120 秒再试。
- 每篇完成后检查三件事：md 存在且大于 1 KB，`images\` 至少 1 个文件，md 里的图片链接都能在 `images\` 找到。失败重试一次，仍失败记 FAIL，继续下一篇。
- 长任务把进度写成 TSV：`时间	OK/FAIL	文件名	耗时`，中断后按文件名跳过已完成项。

## 支持的输入

| 类型 | 格式 |
|------|------|
| PDF | 论文、书籍、扫描件 |
| Word | .docx |
| PPT | .pptx |
| 图片 | .jpg、.png（OCR） |

## 直接调用 API（后备）

### 1. 检查 Token

```powershell
# Windows（PowerShell）
echo $env:MINERU_TOKEN
# 若为空，设置 Token
$env:MINERU_TOKEN = "your_api_key_here"
```

```bash
# Linux/macOS
echo $MINERU_TOKEN
export MINERU_TOKEN="your_api_key_here"
```

### 2. 提交解析任务

```bash
curl -X POST "https://mineru.net/api/v4/extract/task" \
  -H "Authorization: Bearer $MINERU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "<文件URL>",
    "enable_formula": true,
    "enable_table": true,
    "language": "en",
    "model_version": "pipeline"
  }'
# 返回 data.task_id
```

**参数选择指南：**

| 场景 | 推荐配置 |
|------|----------|
| 英文论文（arXiv） | `language: en` |
| 中文论文/教材 | `language: ch` |
| 复杂表格/特殊版面 | `model_version: vlm`（较慢但更准确） |
| 快速预览 | `model_version: pipeline`（默认） |

### 3. 轮询结果

```bash
curl "https://mineru.net/api/v4/extract/task/<task_id>" \
  -H "Authorization: Bearer $MINERU_TOKEN"
# data.state: pending → running → done / failed
```

重复调用直到 `"state": "done"`，然后下载 `data.full_zip_url`。

### 4. 下载并解压

```powershell
# PowerShell
Invoke-WebRequest -Uri "<zip_url>" -OutFile "result.zip"
Expand-Archive -Path "result.zip" -DestinationPath "./output"
```

```bash
# bash
curl -o result.zip "<zip_url>"
unzip result.zip -d ./output
```

解压后结构：

```
output/
├── full.md           # 完整 Markdown（主要使用此文件）
├── content_list.json # 结构化内容列表
├── images/           # 提取的图片
└── layout.json       # 版面分析结果
```

## 批量解析（多文件）

```bash
# 1. 申请上传链接，单次最多 50 个文件
curl -X POST "https://mineru.net/api/v4/file-urls/batch" \
  -H "Authorization: Bearer $MINERU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"files": [{"name": "paper1.pdf"}, {"name": "paper2.pdf"}], "model_version": "pipeline"}'
# 返回 data.batch_id 与 data.file_urls

# 2. 逐个 PUT 上传，不要设置 Content-Type；上传完成后服务端自动提交
# 3. 轮询批量结果
curl "https://mineru.net/api/v4/extract-results/batch/<batch_id>" \
  -H "Authorization: Bearer $MINERU_TOKEN"
# data.extract_result[].state 与 full_zip_url
```

批量接口对同一账号的请求频率有限制，短时间内反复提交会返回 429。先跑 1 个文件确认链路，再按 5–20 个一批串行提交。

## 限制

| 项目 | 限制 |
|------|------|
| 单文件大小 | 200 MB |
| 单文件页数 | 200 页 |
| 单次申请链接 | 50 个文件 |
| 每日优先额度 | 1000 页，超出后排队变慢 |

## 参考资源

- API 文档：https://mineru.net/apiManage/docs
- GitHub：https://github.com/opendatalab/MinerU
