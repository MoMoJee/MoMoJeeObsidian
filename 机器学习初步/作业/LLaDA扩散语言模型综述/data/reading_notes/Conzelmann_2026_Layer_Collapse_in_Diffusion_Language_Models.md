# Conzelmann et al. 2026 — Layer Collapse in Diffusion Language Models

- 目录：`data/mineru/Conzelmann_2026_Layer_Collapse_in_Diffusion_Language_Models`
- 发表处：arXiv 预印本（PDF 未标注会议）
- 机构：Tübingen AI Center、Max Planck Institute for Intelligent Systems、ELLIS Institute Tübingen
- 类型：分析（对 LLaDA 内部表征与压缩行为的批评性研究）

## 问题

扩散语言模型已接近同规模 AR，但内部激活如何随层传播并不清楚；量化、剪枝经验又都来自 AR。作者检验这些经验能否迁移到从头预训练的 LLaDA-8B。

## 方法

主诊断是逐 token 的层间余弦相似度：两层表征几乎共线就视为冗余。校准集为 128 条长 2048 的 C4 序列，对 DLM 额外按 $t\sim U[0,1]$ 掩码并重复 4 次。第二诊断是权重谱的 Hill 指数，用重尾程度区分训练不足与过度训练。控制实验用 Pythia-160M、100B FineWebEdu token，训练一对仅目标函数不同的 AR/DLM。压缩用 WANDA 剪枝与 GPTQ 量化。

## 数据与规模

主模型 LLaDA-8B 与 Llama-3.1-8B；对照 Qwen-2.5-7B 与 Dream-7B。评测 6 项常识问答（ARC-C、HellaSwag、PIQA、Winogrande、BoolQ、OBQA）与 GSM8K 5-shot。校准 128 条 C4；160M 对在 8×A100-80G 上各训练 100B token。

## 主结果

- 剪掉 LLaDA-8B 第 3848 通道，GSM8K 从 83% 降到 0%（-83）；Llama-3.1-8B 剪掉最高幅值通道 291，从 83% 降到 79%（-4）。表 1。
- 3-bit GPTQ 下，LLaDA 的 GSM8K 只降 1.8%，Llama-3.1-8B 降 64.7%。摘要、图 5。
- 平均 50% 稀疏度时，把更多稀疏度分给早层，LLaDA 比反向分配高 8.4%；Llama 同样做法低 8.4%。摘要、图 5。
- LLaDA 早层相似度极高，去掉 super-outlier 后仍高于 Llama；Llama 是早层区分、深层冗余，方向相反。图 3。
- 160M 对照：DLM 早层相似度 0.877、深层 0.787；AR 为 0.818、0.829。表 2。

## 作者承认的局限

结论主要基于 LLaDA-8B 与 Llama-3.1-8B；LLaDA 是作者所知唯一完全从头预训练的大规模 DLM，Dream 等从 AR 微调的模型看不到该现象；160M 对照没有 super-outlier，作者认为要更大规模才会出现；推广到多尺度需要大量 GPU，未做。

## 可支撑的论点

- 本文认为，掩码扩散的训练目标改变了层级冗余：LLaDA 早层更冗余、可承受更强压缩，而 AR 的最优稀疏分配相反（表 1、图 5）。
- 本文认为，super-outlier 是必需的信息载体，不是普通离群通道：单通道剪枝即崩溃，说明 LLaDA 的压缩鲁棒性有明确边界；WANDA 会保护该通道，所以不与“DLM 更耐压缩”矛盾。

## 可引用图

- 图 1（`images/e0be660b54b9f4554c47efef979a5cfd9bf9785152890b0ea5e98d2ed82581ec.jpg`）：LLaDA 与 Llama 的激活热图。
- 图 3（`images/42da3090122e5ee359fadcc6bbe6ea342a280c7918a86e1f1b4c0ed2fbed5355.jpg`）：层间余弦相似度，含去掉最大离群通道后的对比。
- 图 2（`images/e9e5c2e76e4dc0ced60d87604dcd97048c051910cc3c559df72a1b593cde5b00.jpg`、`images/0cfeded222423bf69fd8170e0f1d65dc441832d763253d1f4e169296bd34fed9.jpg`）：两模型的 top-5 QKV 通道幅值。

## 关联

批评。它不提出生成方法，而是指出 LLaDA 内部表征与 AR 的结构差异，反驳照搬 AR 量化/剪枝配方的做法。
