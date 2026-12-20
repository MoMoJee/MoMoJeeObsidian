# Li et al. 2026 — A Survey on Diffusion Language Models

- 目录：`data/mineru/A_Survey_on_Diffusion_Language_Models`
- 发表处：arXiv:2508.10875v3（2026-06-04）
- 机构：转换稿未标注；项目页为 VILA-Lab/Awesome-DLMs
- 类型：综述

## 问题

扩散语言模型数量快速增加，但从连续、离散、混合范式，到预训练与后训练、推理加速、多模态应用的系统梳理仍然缺少；已有综述多集中在某一类模型或某一类加速方法。

## 方法

按扩散空间把 DLM 分为连续、离散与混合 AR-Diffusion，分别说明前向/反向过程与代表模型；训练部分覆盖从 AR 初始化、从零预训练、SFT，以及 DoT、DCoLT、SEPO、d1、diffu-GRPO、SPG、VRPO 等后训练；推理部分按并行解码、unmask/remask、guidance、KV/feature cache、step distillation 分类；再列多模态模型与代码、生物、机器人应用。性能部分汇总原文数字，用图 6 按模型规模展示趋势。

## 数据与规模

表 1 列了 20 余个模型的参数与训练数据：D3PM 70M/65B token，MDLM 110M/622B，DFM 1.7B/2.5T，TESS-2 7B/360B，LLaDA 1B 与 8B/2.3T，Dream 7B/580B，LLaDA-V 8.4B/3M 图文样本，MMaDA 8B/900B 图文 token，Mercury 用万亿级 token。综述本身不做实验，算力未报告。

## 主结果

- 表 1 显示公开 DLM 多数仍在 7B–8B，LLaDA 为 8B、2.3T token；§8.1 提到 LLaDA2.0 已开始扩大规模，但同期 AR 已到 405B–1T。
- 性能趋势（图 6）：DLM 在 PIQA、HellaSwag 上与同规模 AR 接近或略低，在 GSM8K、GPQA、MATH 上常高于同规模 AR；MMaDA、LLaDA-V 在多模态任务上常超过 AR 多模态模型；DiffuCoder 的 HumanEval 有竞争力；Gemini Diffusion、Mercury 在 DLM 内部领先。原文没有给统一的数值表。
- 推理加速的汇总数字：Fast-dLLM 最高 27.6×，dKV-Cache 2–10×，dLLM-Cache 9×，Elastic-Cache 45×，DLM-One 500×，TiDAR 5×，Mercury Coder 比速度优化 AR 高 10×（§4，均为被引工作报告的数字）。
- 领域挑战（§8.1）：并行解码 curse 会在少步数时放大多 token 依赖错误；多数 DLM 上下文上限 4,096，全双向注意力使推理复杂度达 $O(N^3)$；公开 DLM 多在 7B–8B，规模验证不足；部署侧缺少 vLLM 级基础设施。

## 作者承认的局限

作者没有单列本综述的检索或覆盖局限；第 8.1 节列的是领域限制：并行与质量权衡、基础设施、长序列/动态长度、可扩展性。第 8.2 节把训练效率、低比特、剪枝蒸馏、多模态统一推理、DLM agent 列为待做方向。

## 可支撑的论点

- 表 1 与 §8.1 给出的规模边界是：LLaDA 8B/2.3T token 是表 1 里从零训练 DLM 的代表，公开 DLM 多数仍在 7B–8B，而 AR 已到 405B–1T，DLM 的“规模化”仍未验证。
- 本文认为图 6 的性能比较是二手汇总、未统一评测协议，只能看趋势；引用具体分数时应回到各模型原文，不能把综述的图当作同条件 benchmark。

## 可引用图

- 图 1（`images/149910999ac15d774228e61ca84843f19b59c8bdb5f0455b2bc5aa941b9c5fcb.jpg`）：连续、离散、多模态三条线的模型时间轴，适合做综述的历史框架图。
- 图 3（`images/cc2ed012c4b19358e5e0141a69b3e51dcda48c1af11333ed4185167cf2603e65.jpg`）：全文分类树，训练、推理、应用三层的目录图。
- 图 5（`images/977ee9910b9c96bf6ee69545436bfa42219a086cda32d3e0dbabd09283cebd8a.jpg`）：并行解码、重掩码、CFG、KV/feature cache、步蒸馏六类推理技术，一图覆盖加速主线。

## 关联

同期。它与 LLaDA 同期，把 LLaDA 作为离散掩码扩散的代表模型，适合作为综述主线的地图。
