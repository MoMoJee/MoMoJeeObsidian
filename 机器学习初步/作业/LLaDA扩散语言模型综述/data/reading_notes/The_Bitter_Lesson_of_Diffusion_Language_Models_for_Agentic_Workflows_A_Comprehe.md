# Lu et al. — The Bitter Lesson of Diffusion Language Models for Agentic Workflows: A Comprehensive Reality Check

- 目录：`data/mineru/The_Bitter_Lesson_of_Diffusion_Language_Models_for_Agentic_Workflows_A_Comprehe`
- 发表处：未报告
- 机构：东南大学、阿里巴巴、南洋理工大学
- 类型：评测

## 问题

扩散语言模型以并行解码承诺低延迟，被期待替代自回归骨干。此前评测集中在通用语言基准，它在依赖环境反馈的多轮流程里能否胜任，没有系统检验。作者考察具身任务的长程规划与工具调用的严格格式。

## 方法

在 AgentBoard 三个环境（AlfWorld 134 题、ScienceWorld 90 题、BabyAI 112 题）上用 ReAct 多轮提示；BFCL-v3 按类别各取至多 50 题，共 758 例。对比 Qwen-8B、Ministral-8B 与 LLaDA-8B、Dream-7B、FdLLM-7B、DVar-8B。另提出 DiffuAgent，把 dLLM 放进记忆、验证、工具选择、格式编辑四个模块单独测量。

## 数据与规模

模型规模 7B–8B；只做推理评测，未训练；算力总量未报告。

## 主结果

- 表 1：平均成功率 Qwen-8B 45.0、Ministral-8B 31.8，LLaDA-8B 7.5、Dream-7B 3.4、FdLLM-7B 3.1、DVar-8B 2.0；平均进度率依次为 62.1、54.9、16.4、8.7、8.9、8.9。
- 表 2：BFCL 总体成功率 Qwen 57.8、Ministral 39.5、DVar 28.0、LLaDA 19.4、FdLLM 15.0、Dream 13.6；多轮 Standard 与 Challenge 上所有 dLLM 均为 0。
- 表 3：dLLM 当记忆模块可用。Qwen 主智能体配 LLaDA 记忆成功率 40.5，配 Qwen 记忆 34.9。
- 附录 D：DCD 把 FdLLM 的 AlfWorld 成功率从 3.3 提到 10.4；AR 反馈只把 DVar 从 0.7 提到 2.2；三种 schema 修补合并后仅 21% 语法恢复、14% 语义正确。
- 图 3：dLLM 连续重复同一动作（retry loop）的频率明显高于 AR 智能体。

## 作者承认的局限

只覆盖 4 个 dLLM 与 AgentBoard 的具身子集、BFCL v1–v3；只做推理期评测，不含微调或强化学习；消融只覆盖部分模块组合，主流程仍由 LLM 承担；未分离“同一模型自验证弱”的混杂因素。

## 可支撑的论点

- 反驳“并行解码的效率优势会转化为智能体能力”：吞吐超过 150 token/s 的 FdLLM 与 DVar，具身平均成功率只有 3.1 与 2.0（表 1）。
- 反驳“通用基准的竞争力可迁移到多轮因果决策与结构约束任务”：dLLM 反复重试同一动作，BFCL 多轮全为 0（表 1、表 2）。
- 作者归因于双向注意力稀释单条观测、缺少逐 token 语法约束（附录 C）；dLLM 只在记忆、工具选择等非因果角色接近 LLM（表 3、图 7）。

## 可引用图

- 图 1（`images/44431526c34fb8d4755f812158e8a795a7a4ffe2d3f1da8c64e2755045eed5d7.jpg`）：效率–性能散点。
- 图 2（`images/a324d5358eb52274cc205a7a6f297fba886a94164d516fc53a5b8401df45ddb9.jpg`）：两类系统性失败。
- 图 5（`images/05dd4be71607a7dea641a431c9be8531c332584e87fab0393b65c64a953673dd.jpg`）：DiffuAgent 结构。

## 关联

批评。它质疑“扩散骨干可替代自回归做智能体”，为综述讨论 LLaDA 的边界提供反例；非因果辅助模块是可用的切口。
