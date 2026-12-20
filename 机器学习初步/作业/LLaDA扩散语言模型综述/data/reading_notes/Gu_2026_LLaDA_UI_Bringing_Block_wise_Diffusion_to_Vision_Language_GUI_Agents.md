# Gu et al. 2026 — LLaDA-UI: Bringing Block-wise Diffusion to Vision-Language GUI Agents

- 目录：`data/mineru/Gu_2026_LLaDA_UI_Bringing_Block_wise_Diffusion_to_Vision_Language_GUI_Agents`
- 发表处：arXiv 2609.13287（预印本，原文未标注会议）
- 机构：Inclusion AI（AGI Research Center、Venus Team）、西湖大学
- 类型：应用（多模态 GUI 智能体）

## 问题

扩散语言模型能块内并行、乱序生成，适合对延迟敏感的交互。GUI 智能体要反复看屏幕、输出带坐标的结构化动作，是自然试验场。但此前扩散模型只用于静态 GUI 定位或单步坐标预测，无人验证它能否在多平台、长程任务上稳定做完整智能体。

## 方法

以 LLaDA2.0-mini-base（16B MoE，块式掩码扩散）为语言骨干，接 SigLIP 初始化的原生分辨率 ViT 与两层 MLP 投影器。预训练三段：S0 只训投影器做图文对齐（5B token），S1 全参训 OCR、grounding、计数与交错数据（70B），S2 加多模态推理与 VQA（70B）。目标是块扩散交叉熵（式 1），配无辅助损失的 MoE 负载均衡、按掩码目标数做 $1/\sqrt{n}$ 的样本重加权（式 3）与互补掩码。第二阶段在 6M 条 GUI 轨迹上全参 SFT，输出 `<think>` 加 `<action>`，覆盖 100 多个中文 App、70 多个英文 App 及桌面与网页。

## 数据与规模

总参数 16.7B；多模态预训练共 145B token（表 2 对比 Qwen2.5-VL 的 4.1T、Qwen3-VL 的 2.2T）；GUI SFT 用 32–64 张 H100，3 epoch，峰值学习率 $1\times10^{-5}$。

## 主结果

- GUI 基准（表 3）：ScreenSpot-V2 90.7、ScreenSpot-Pro 52.9、AndroidWorld 53.5、MobileWorld 25.6、OSWorld-Verified 29.4、WebVoyager 56.9；Qwen3-VL-8B 为 93.0 / 52.7 / 47.9 / 9.4 / 33.9 / 45.2，LLaDA-UI 在四项上更高。
- 预训练基座（表 2）：MMMU 56.2、MathVista 70.5，均高于 LLaDA-V 与 SDAR-VL。
- 配对非缓存 API 延迟（表 5）：平均快 3.579×（Web）、6.826×（OSWorld）、8.951×（MobileWorld）。
- 解码消融（表 4，中间 checkpoint）：EOS 早停成功率 42.7%，关 EOS 为 52.6%，块 64/16 步降到 33.0%。
- 长程诊断（表 6、表 7）：解析率 98.65%、坐标合法率 100%，但完全重复动作占 18.82%；最优 1–5 步的任务成功率 62.96%，20 步以上降到 14.29%。

## 作者承认的局限

三条：长程任务会重复动作、陷入无效循环；超大截图与小目标上定位和感知退化，OSWorld 暴露最明显；交互表现对块大小与去噪步数敏感，超参一变，成功率与延迟都会明显变化。

## 可支撑的论点

- 块式扩散可支撑真实 GUI 智能体，且在四项基准上超过同量级自回归模型，说明并行解码不只是文本基准上的技巧（表 3）。
- 瓶颈已从“格式能否生成对”转到“长程能否恢复”：格式合法率 98.59%，20 步以上成功率只有 14.29%（表 6、表 7）。
- 本文认为，表 5 的延迟优势是排除 Qwen 缓存命中后的固定输入单次调用，作者也说明不代表吞吐。

## 可引用图

- 图 1 右（`images/49ed6bb3c01ed41ea3fca08ecf316166bbf39d4ec6a55586925582517ace5887.jpg`）：AndroidWorld 单任务的逐步去噪，展示块扩散如何还原推理与动作。
- 图 2（`images/37cb0b6b06529e7dd1d0721d0b98712d1d09e63fb0d3572ae883a81acf047023.jpg`）：ViT、投影器与 LLaDA2.0 解码器的整体结构。

## 关联

应用。把 LLaDA2.0 的块扩散推到多模态智能体，是主线从语言建模走向可执行交互的端点；本文认为其价值在证明范式可用，而非给出新的扩散机制。
