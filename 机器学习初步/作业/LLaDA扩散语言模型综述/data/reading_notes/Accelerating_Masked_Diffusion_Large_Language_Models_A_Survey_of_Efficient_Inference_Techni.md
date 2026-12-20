# Gwak et al. 2026 — Accelerating Masked Diffusion Large Language Models: A Survey of Efficient Inference Techniques

- 目录：`data/mineru/Accelerating_Masked_Diffusion_Large_Language_Models_A_Survey_of_Efficient_Inference_Techni`
- 发表处：IJCAI-26 Survey Track
- 机构：KAIST AI、延世大学
- 类型：综述

## 问题

dLLM 的并行生成不自动带来实际加速。已有工作常把算法步数、每步前向成本、策略开销与系统开销混在一起，缺少可比的延迟口径。作者要给出统一的推理成本框架。

## 方法

综述不提出新方法。核心是式 1 的延迟分解：一次请求的延迟近似为 $\sum_t(G_t C_{fwd}+C_{policy})+C_{sys}$，其中 $T$ 是细化步数，$G_t$ 是第 $t$ 步的前向次数，$C_{fwd}$ 是单次前向成本，$C_{policy}$ 是选点、重掩码、停止等策略开销，$C_{sys}$ 是调度与显存管理等系统开销。方法按三个轴分类：算法（调度与策略、解码算法、蒸馏）、架构与系统（稀疏与量化、扩散感知缓存、服务）、推理时扩展（guidance 与搜索）。

## 数据与规模

未报告。本文没有新实验，也没有模型规模、数据量、硬件或评测集；范围限定为 masked/discrete dLLM，连续 embedding 扩散被明确排除。

## 主结果

- 式 1 把速度来源拆成 5 项：$T$、$G_t$、$C_{fwd}$、$C_{policy}$、$C_{sys}$，降低 $T$ 只是其中一个杠杆。
- 表 1 把方法整理为 3 个轴、7 个族：算法 3 族，架构/系统 3 族，推理时扩展 1 族。
- 表 2 把 3 类部署目标（batch 约 1 的延迟、吞吐、质量关键）映射到不同杠杆；延迟优先看 $T$ 与 $C_{sys}$，吞吐优先看 $C_{fwd}$ 与缓存。
- 全文未报告任何实测延迟、吞吐或显存数字；作者明确说本文不引入新 benchmark。

## 作者承认的局限

只覆盖 masked/discrete 扩散语言模型，连续 embedding 路线需要单独处理。领域内缺少标准化的 dLLM 推理效率 benchmark，跨论文比较受模型规模、评测协议与硬件配置影响。训练效率（数据效率、从 AR 模型适配）不在讨论范围。

## 可支撑的论点

- 评价 dLLM 加速时应同时报告 $T$、$G_t$ 与实际前向次数，单看步数会误判收益（式 1、第 7.3 节）。
- 本文认为，这篇综述提供的是比较框架，没有给出统一实测；引用它时不能把某一方法的论文自报 speedup 当作跨系统结论。

## 可引用图

- 图 1（`images/7d62ec5459c63d2b19ac805ae670ad53fe0fcc8bdd87ff48419368ee441fd4ce.jpg`）：masked 扩散解码的端到端推理回路，标出 $C_{policy}$、$G_t C_{fwd}$ 与 $C_{sys}$ 在流程中的位置，适合作为综述的成本分解示意图。

## 关联

扩展。它把 LLaDA 之后的推理加速工作整理成统一的成本框架，属于主线的系统化延伸。
