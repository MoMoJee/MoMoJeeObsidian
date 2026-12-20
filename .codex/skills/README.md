# 学术写作技能组

本目录下的写作类技能来自 BELP 项目的本地适配版本，2026-10-25 并入本仓库。三个主技能分工如下，另有审稿与配图技能配合。

## 主技能

| 技能 | 负责 | 不负责 |
|---|---|---|
| `academic-research-suite` | 选题收敛、分阶段规划、提纲、证据映射、实验 agent 计划 | 逐句润色、LaTeX 排版 |
| `nature-writing` | 按论文类型搭论证链，写摘要、引言、方法、结果、讨论、结论 | 已有中文稿的逐句修改、文献库管理 |
| `research-writing-skill` | 中文为主的章节起草、修改、逻辑修补、审稿回复 | 从零规划整篇论证、图表代码 |

配合技能：

| 技能 | 用途 |
|---|---|
| `nature-reviewer` | 投稿前按审稿人视角评估新颖性、证据与写作 |
| `nature-response` | 审稿意见回复、逐条应答、语气与证据对齐 |
| `paper-polish` | 已有成稿的语言润色、去 AI 腔、中译英 |
| `anti-defensive-writing` | 去掉防御性、自我批评、工作汇报式表述 |
| `academic-writing` | 轻量入口：STEM 摘要、章节、文献综述的通用写法 |
| `latex-writing` | 中文 XeLaTeX 排版、公式、三线表、编译修复 |
| `mineru`（`others/SKILL.md`） | PDF 转 Markdown、抽取原文插图；用 PATH 里的 `mineru-downloader` |
| `scibox-figure` / `scibox-diagram` | 数据图模板；明确要求可编辑框图时用 draw.io |
| `supervisor-research` | 逻辑骨架、引言、保义润色、审稿评估的专题工具 |

## 路由

1. 从零写一篇论文：先用 `academic-research-suite` 的 `plan` 或 `outline-only` 固定研究问题、章节与证据表，再用 `nature-writing` 逐节起草。不要同时启动 `academic-paper` 与 ARS 完整流程。
2. 已经有完整中文草稿，只需要改语言：`research-writing-skill` 做结构与句子修改，`paper-polish` 做最后一遍语言层润色。
3. 已有英文稿或中译英：`paper-polish`，保留数据、公式、术语与引用。
4. 审稿回复：`nature-response`；需要模拟审稿时用 `nature-reviewer`。
5. 排版与图表：`latex-writing` 与 `scibox-figure`；正文与图件分开检查。

## 写作流程（综述与论文通用）

1. 先定范围：子领域、时间窗、纳入标准、读者。范围含糊会让全文失焦。
2. 定组织原则：按机制、方法或应用分组，不按年份罗列。
3. 每节先写论证链：问题 → 已有做法 → 未解决的缺口 → 本节要证明的判断。
4. 每个自然段只承担一个判断，按“判断—证据—解释—边界”展开。
5. 综述要有作者立场与推理，不用“某某报告了 X，某某报告了 Y”的清单式写法。
6. 定量结论绑定文献、页码或图表号；跨论文比较写明测试条件。
7. 结论不引入新数据、新引用或新机制，只回收主线并交代边界。

## 质量门

交付前逐项检查，命中即改：

- 每个关键判断都有引用或本文数据支撑；正文引用与参考文献一一对应。
- 连续三段以上用“作者 + 年份 + 结论”的句式，视为清单化，改成按机制归并。
- 段落长度有变化；连续五句字数接近时插入短句或合并长句。
- 每页破折号不超过 2 个，分号不超过每千字 2 个。
- 删掉“值得注意的是”“不难发现”“在某种意义上”“赋能”“助力”“里程碑”一类填充与空泛词。
- 删掉“不是……而是……”“不仅……而且……”这类对比与递进框架，除非确实在纠正一个具体误解。
- 摘要包含问题、方法、最强结果（带数字或比较）、边界；不写空泛承诺。
- 标题具体、可检索，不用 novel、advanced、powerful 一类形容词。
- 所有“首次”“领先”“最优”绑定比较对象与条件；不能绑定就改成中性陈述。

详细规则按需读：

- `academic-research-suite/ars/academic-paper/references/writing_quality_check.md`
- `academic-research-suite/ars/academic-paper/references/academic_writing_style.md`
- `nature-writing/references/article-architecture.md`
- `nature-writing/references/paragraph-flow.md`
- `nature-writing/references/related-work.md`
- `nature-writing/static/fragments/paper_type/review.md`

## 外部工具调用纪律

本节适用于 MinerU、PDF 抽取、编译、格式转换等一切本机工具。开始前逐条确认：

1. 先查 PATH：`Get-Command <tool>`。已有维护中的命令行工具就直接用，不另写替代脚本。
2. 安装版优先。`D:\PROJECTS\*` 下的同名目录是开发仓库，不读、不改、不运行。
3. 不覆盖工具自带配置。`--token`、`--proxy` 这类参数只在确认配置失效时使用；环境变量可能是过期值，传入后会把本来可用的配置顶掉。
4. 小批量串行。先跑 1 个样本确认输出结构，再逐篇或小批提交。开始前确认没有残留的上一个进程；同一账号短时间内重复请求会触发 429，遇限流等 60–120 秒再试。
5. 失败留证据。保存原始日志和错误码，401（凭证）与 429（限流）分开处理，不改工具代码绕过。
6. 校验产物再往下走：文本非空、图片文件存在且与正文引用对得上、文件名与源文件一一对应。
7. 长任务把进度写成文件（时间、状态、文件名、耗时），中断后按已完成项跳过。

## 项目落盘

论文类任务在用户指定目录内建立独立工作区，建议结构：

```
docs/        PLAN、写作与证据规范、文献清单、检索记录、图件清单
data/        reference_manifest.csv、evidence_matrix.csv
manuscript/  review_draft.md、review.tex、references.bib
figures/     脚本生成的图件
src/         绘图与版面检查脚本
logs/        复读与检查记录
```

正文、证据表与参考文献分开维护。证据矩阵至少包含判断、来源键、页码或图表、证据类型、适用条件、核验状态。

## 维护说明

- 这三个主技能是 BELP 上游版本的本地副本。修改时优先在本目录内做小范围适配，不改上游结构。
- 原 BELP 适配段落引用了 `docs/POFSS/` 与 `JournalArticleWriting-POFSS/`，本仓库没有这些目录，相关段落已替换为本仓库约定。
- `.github/skills` 下是旧的基础技能副本，不在此处维护。
