# Yang et al. 2025 — MMaDA: Multimodal Large Diffusion Language Models

- 目录：`data/mineru/Yang_2025_MMaDA_Multimodal_Large_Diffusion_Language_Models`
- 发表处：NeurIPS 2025（PDF 页脚标注，arXiv 2505.15809）
- 机构：普林斯顿大学、北京大学、清华大学、字节跳动 Seed
- 类型：方法（统一多模态扩散基座）

## 问题

已有的统一多模态模型要么全自回归，要么“文本自回归 + 视觉扩散”，且工作重点都在预训练架构，非自回归条件下的后训练方法基本空白。作者要验证：一个纯扩散的共享架构能否同时做文本推理、多模态理解和文生图，并且能吃下 CoT 与强化学习。

## 方法

文本用 LLaDA 的分词器，图像用 Show-o 的 MAGVIT-v2 量化器（下采样 $f=16$、码本 8192，$512\times512$ 图变成 $32\times32=1024$ 个离散 token），两种模态共用同一个掩码预测目标：只在被掩码位置算交叉熵，并乘 $1/t$（式 1）。后训练分两段：先用统一的 `|特殊符| 推理过程 |特殊符| 结果` 格式做混合长 CoT 微调，prompt 保持干净、只对结果加噪（式 2）；再用 UniGRPO，对每条回答采一个掩码比例 $p_i\sim U[0,1]$、单次前向估计被掩码 token 的对数似然（式 3–4），套 clipped 代理目标与 KL 正则（式 5）。与 LLaDA 用 128 次蒙特卡洛、d1 固定掩码比并随机掩问题不同，UniGRPO 不掩问题、掩码比逐轮变化，奖励按任务取正确性、格式、CLIP 与 ImageReward。

## 数据与规模

以 LLaDA-8B-Instruct 权重初始化，8B 参数。三阶段：Stage1 先 200K 步基础语言与图文数据，再 400K 步换成更多样图文对；Stage2 用指令与推理数据 50K 步；Stage3 UniGRPO 50K 步。数据源包括 RefinedWeb、ImageNet-1k、CC12M、SA1B、LAION-aesthetics-12M、JourneyDB、Alpaca、LLaVA-1.5、LIMO、s1k、OpenThoughts、AceMath、GeoQA、CLEVR。训练用 64×A100 80GB、全局 batch 1280、学习率 5e-5。

## 主结果

- 表 2（多模态理解）：POPE 86.1、MME 1410.7、Flickr30k 67.6、VQAv2 76.7、GQA 61.3、MMMU 30.2、MMB 68.5、SEED 64.2；POPE 与 SEED 高于 LLaVA-v1.5（85.9、58.6），MME 与 VQAv2 略低。
- 表 3（文生图）：WISE Natural 0.67（SDXL 0.43、Janus 0.16）、ImageReward 1.15（SDXL 1.13）、CLIP 32.46（SDXL 32.12）、GenEval 总分 0.63（SDXL 0.55、Janus 0.61）。
- 表 4（文本）：MMLU 68.4、ARC-C 57.4、GSM8K 73.4、MATH 36.0、GPQA 28.4；相对 LLaDA-8B 的 65.9/47.9/70.7/27.3/26.1 全面提升，但 MMLU 仍低于 Qwen2-7B 的 70.3。
- 表 5（去噪步数）：文生图 15 步 CLIP 31.7、50 步 32.0、1024 步 32.8；文本 256 步 MMLU 65.7、1024 步 66.9，说明少步掉点有限。

## 作者承认的局限

未单列 Limitations。结论只给两条未来工作：扩大预训练与后训练的规模；用 TraceRL 一类扩散原生 RL 替换当前 UniGRPO。正文没有报告失败案例或算力代价的分解。

## 可支撑的论点

- 同一套掩码扩散目标可以同时覆盖文本与离散图像 token，8B 规模下理解与生成都不需要模态专用头（表 1 的设计对比、表 2–3）。
- 本文认为，把 LLaDA-8B-Instruct 直接续训成多模态模型会牺牲纯文本能力：MMLU 68.4 高于 LLaDA 的 65.9，说明联合训练没有明显负迁移，但 MMLU 与 MATH 的增益也可能来自 CoT 数据和 RL，不应全部记在“统一扩散架构”账上（表 4 缺消融）。

## 可引用图

- 图 2（`images/c3c73b4a21964e90de6fb5edca228468d398aecd42263ccb814f0710a3115185.jpg`）：三阶段流水线，含统一 token 化、混合 CoT 与 UniGRPO，适合做综述的多模态扩展示意图。
- 图 3（`images/d821ad4cd4e5cc4a3f52ecf64155ea010e5faf0af1c9bb9349ba52862232360d.jpg`）：三类任务指标随训练同步上升，可说明跨任务协同。

## 关联

扩展。直接以 LLaDA-8B-Instruct 为语言塔，把掩码扩散推到多模态理解与生成；与 LLaDA-V 同期，但路线不同：LLaDA-V 保留连续视觉特征、只做理解，MMaDA 把图像也离散化、连生成一起做。
