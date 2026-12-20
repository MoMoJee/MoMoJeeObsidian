# Tseng et al. 2025 — Diffusion-based Large Language Models Survey

- 目录：`data/mineru/Diffusion_based_Large_Language_Models_Survey`
- 发表处：未标注
- 机构：未标注
- 类型：综述

## 问题

DLLM 的工作分散在连续扩散、离散吸收态、混合架构几条线上，术语与比较口径不统一。作者要给出分类框架，并理清扩散与自回归的理论关系、互相迁移和评测缺口。

## 方法

按四条轴分类：Markov 与非 Markov 采样、分类器与无分类器引导、噪声调度、是否显式时间条件（表 I）。按时间分四段：DDPM/DDIM/D3PM 基础（2015–2020）、文本适配（2021–2022）、混合架构（2023–2024，Block Diffusion、latent diffusion、DifPO、speculative）、多模态与指令微调（2024–2025）。另设章节讨论 AR 与扩散的互操作（τ-hyperschedule、GIDD）、知识迁移、推理协作、加速、采样、微调（SFT、RLHF/DPO、d1 的 diffu-GRPO）、评测与应用。

## 数据与规模

综述，无自有实验，无模型规模与算力。

## 主结果

无自有结果。转引：SEDD 约 100 步可匹配 AR 延迟，去掉 KV cache 依赖后吞吐提高 4–6 倍（§VII）；David helps Goliath 在 t=0.4T 早停，减少 40% 去噪步数（§VII）；reparameterized 离散扩散可在数十步内生成连贯文本，而连续嵌入扩散常需数百到数千步（§VII）。

## 作者承认的局限（列为挑战）

推理延迟（数十到数百步）；序列长度刚性；标准语言建模指标下弱于 AR；全局连贯性受均匀或块状加噪限制；对齐需额外推理开销；连续映射带来编码与重建误差；去噪后难以回改早期错误；混合架构工程复杂。作者另指出评测多报步数而非端到端延迟。

## 可支撑的论点

- DLLM 可按“噪声核 + 引导方式 + 调度 + 时间条件”四条轴比较，LLaDA 属于吸收态、无分类器引导的一支（表 I 的分类轴；§VIII）。
- 本文认为，把 AR 与扩散写成同一连续谱（hyperschedule）比“范式替代”的叙事更贴合现有证据；但其加速数字多为转引，引用时需回原文核对。

## 可引用图

- 图 1（`images/d4f40f8dc8dc774049e02f0d7bd43eb77e144e9055d6553da39dad988444d6a9.jpg`）：2020–2025 年主要扩散模型的时间线。
- 图 2（`images/2995c8a9fe45c275a7740a8cdfa9fe4f9ac7ea51aef48181de1e5bf975116c67.jpg`）：2021–2025 年 DLLM 演进，标注离散/连续、AR 结合与推理加速。
- 图 6（`images/04b0f32b50fc3fe9c863fc3a5a2a955bcd028c8c56e0440bbde90948cdc0c732.jpg`）：各类推理加速手段相对 AR 的加速比。

## 关联

同期综述。为 LLaDA 提供坐标系；其中“AR 是扩散在特定调度下的特例”一节可直接用作综述的理论背景。
