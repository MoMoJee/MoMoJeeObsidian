---
name: excalidraw-handwriting
description: "Use when: 需要为笔记中的图片（习题图、例题图等）创建配套的 Excalidraw 手写文件，并在图片下方插入嵌入链接。扫描指定 Markdown 文件中的图片，逐张生成包含该图片的 .excalidraw.md 手写画布，支持逐个命名、默认命名、自定义链接宽度、幂等重跑。关键词：手写文件、图片手写画布、习题配图手写、excalidraw 手写、图片嵌入画布。"
argument-hint: "要处理的 md 文件或目录路径（可用 -n 逐个命名、-v 指定 vault）"
---

# Excalidraw 手写文件生成工具

为笔记中的每张图片创建一份配套的 Excalidraw 手写文件（内容即该图片），便于直接看图写解答；
同时在该图片下方插入 空行 + `![[xxx.excalidraw|宽度]]` + 空行 三行链接，让手写文件在笔记中直接显示。

**脚本位置（绝对路径）：** `D:\PROJECTS\ExcalidrawHandwriting\create.js`

## 调用格式

```bash
node "D:\PROJECTS\ExcalidrawHandwriting\create.js" <md文件或目录...> [选项]
```

### 输入格式

| 格式 | 说明 |
|------|------|
| `笔记.md` | 处理单个 Markdown 笔记中的全部图片 |
| `章节目录` | 递归处理目录内所有 Markdown 笔记（自动跳过 `.excalidraw.md`） |
| 多个输入 | 可同时给出多个文件/目录 |

### 选项

| 选项 | 说明 | 默认值 |
|------|------|--------|
| `-n, --name <名字>` | 按发现顺序逐个指定手写文件名（不含 `.excalidraw.md`），可重复 | — |
| `--map <图片=名字>` | 按图片文件名映射命名，可重复 | — |
| `-i, --interactive` | 逐个询问文件名（回车用默认，输入 s 跳过） | 否 |
| `--only <图片名>` | 只处理指定图片（可带/不带扩展名，逗号分隔、可重复） | 全部 |
| `-w, --width <参数>` | 插入链接的竖线参数；`none` 表示 `![[xxx.excalidraw]]` | `400` |
| `-v, --vault <目录>` | vault 根目录，用于查找附件文件夹中的图片，可重复 | — |
| `--max-size <像素>` | 插入画布时图片的最大边长 | `600` |
| `--force` | 就地重建已存在的画布（⚠ 覆盖已有手写内容） | 否 |
| `--dry-run` | 只预览，不写入任何文件 | 否 |

### 默认命名

`<笔记名>-<图片名>.excalidraw.md`（同名冲突自动加 `-2`、`-3`）

## 操作步骤

### 1. 确认输入

- 确认要处理的 md 文件（或目录），以及是否处理其中全部图片
- 若只处理部分图片，用 `--only` 过滤
- 若需要逐个命名，用 `-n` 按顺序给出，或加 `-i` 交互式命名

### 2. 确定 vault 路径

图片常放在附件文件夹（如 `attachments/`），必须用 `-v` 指定 vault 根目录才能找到。

MoMoJee 的 vault 路径：`D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian`

### 3. 先 dry-run 预览，再执行

```bash
# 预览
node "D:\PROJECTS\ExcalidrawHandwriting\create.js" \
  "D:\...\习题 3.1.md" \
  -v "D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian" \
  --dry-run

# 执行（默认命名、链接宽度 400）
node "D:\PROJECTS\ExcalidrawHandwriting\create.js" \
  "D:\...\习题 3.1.md" \
  -v "D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian"

# 逐个命名 + 链接宽度 600
node "D:\PROJECTS\ExcalidrawHandwriting\create.js" \
  "D:\...\习题 3.1.md" \
  -n "第1题" -n "第2题" -w 600 \
  -v "D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian"

# 只处理其中一张图片
node "D:\PROJECTS\ExcalidrawHandwriting\create.js" \
  "D:\...\习题 3.1.md" \
  --only "Pasted image 20260420232651.png" \
  -v "D:\PROJECTS\MoMoJeeObsidian\MoMoJeeOsidian"
```

### 4. 验证输出

- 每张图片输出两行：`✅ 已创建 xxx.excalidraw.md` 和 `✅ 已插入 ![[xxx.excalidraw|400]]`
- 结束汇总：`完成: 创建 x  复用 x  插入链接 x  跳过 x  未找到 x  失败 x`
- 已有链接的图片显示 `⏭ 已存在手写链接，跳过`，重复运行安全

## 行为说明

- 识别 `![[图片.png]]`、`![[图片.png|宽]]`、`![alt](路径)` 三种写法，自动忽略 frontmatter、代码块、行内代码中的内容
- 生成的画布 fileId 为图片内容 SHA-1，与 Excalidraw 插件原生格式一致；图片按比例缩放到最大边 600px，居中放置
- 在原 md 中图片下方插入三行（空行、链接、空行）；图片独占一行时插在该行之后，混在文字中时插在图片引用之后
- 保留原文件换行风格（LF/CRLF）
- 重复运行幂等：图片后已有手写链接则跳过；链接被手动删除但画布仍在时直接复用

## 常见问题

**提示"未找到图片文件"**
→ 加 `-v <vault根目录>`，脚本会在 vault 内递归查找

**想调整笔记中画布的显示宽度**
→ 用 `-w <像素>` 重新运行前先删掉旧链接行，或直接手动修改链接中的数字

**画布已存在但图片引用变了**
→ 用 `--force` 就地重建（会覆盖手写内容，谨慎使用）

**Windows 路径中的反斜杠**
→ PowerShell 中用反斜杠并给路径加引号

## 技术说明

- 纯 Node.js 实现（仅依赖 `lz-string`），不需要浏览器
- 生成文件结构：frontmatter + `## Embedded Files`（`sha1: [[图片链接]]`）+ compressed-json 代码块（LZString 压缩的 scene JSON）
- 本操作会修改笔记（插入三行链接）并新建 `*.excalidraw.md` 文件，仅在用户明确要求时执行
