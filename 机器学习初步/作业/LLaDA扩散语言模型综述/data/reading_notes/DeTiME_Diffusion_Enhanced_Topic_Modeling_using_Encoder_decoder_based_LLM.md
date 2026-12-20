# Xu et al. 2023 — DeTiME: Diffusion-Enhanced Topic Modeling using Encoder-decoder based LLM

- 目录：`data/mineru/DeTiME_Diffusion_Enhanced_Topic_Modeling_using_Encoder_decoder_based_LLM`
- 发表处：未标注（正文无会议或期刊信息）
- 机构：Amazon
- 类型：应用（主题建模与主题内容生成）

## 问题

神经主题模型多用词袋重建，语义信息弱；把 LLM 句向量直接用于主题建模时聚类性不足，作者引用已有评测：最好的句向量在 k-means 下平均 v-measure 仍低于 0.44。上下文主题模型只重建词袋，缺少从主题分布回到文本的通道。

## 方法

先用复述任务改造 FlanT5：句对取自 STS benchmark 中相似度高于最大值 80% 的样本，共 22,278 对；训练 prefix 参数与 CNN 自编码器，把编码器末层隐状态压成定长向量，FlanT5 与 CNN 在主题建模阶段冻结。VAE 的 enc3 由嵌入 e 得到 μ、logσ，采样后 softmax 得主题分布 t；dec3 用主题词矩阵 $E=\mathrm{softmax}(e_Te_V^T)$ 重建词袋 $X'=tE$。第二个自编码器把词袋编码 t′ 与 t 相加，经 dec4 重建嵌入 e′（式 3）。损失为词袋交叉熵、嵌入 MSE 与 KL 之和（式 4）。生成阶段用 DDPM 调度的残差全连接网络在嵌入空间去噪（式 5–6），再送入 FlanT5 解码器。

## 数据与规模

AgNews、20Newsgroups、bbc-news 三个带标签数据集，主题数 20；FlanT5-base 248M；训练用 AWS K80；未报告 token 量与训练时长。

## 主结果

- 表 1（三数据集、10 次平均）：NMI 0.2983，ETM 0.2502、CTM 0.1641；Km-NMI 0.3463，ETM 0.2400；Km-Purity 0.5929，ETM 0.4063。
- 表 1：$C_v$ 0.7203，低于同框架去掉残差的 DeTiME resi（0.7435），高于 CTM（0.6966）；去掉词袋重建的 DeTiME bow 的 NMI 降到 0.1300。
- 表 2：20Newsgroups 的可读性 FRE 从 T=0 的 −25.96 升到 T=500 的 51.14、T=1000 的 54.25；bbc-news 从 6.86 升到 60.94。
- 400 条生成文本由 3 名标注者评 fluency 与 grammar，相对基线的 t 检验 $p<10^{-14}$（§4.2）。

## 作者承认的局限

未测 BART 与 LoRA；受模型规模限制；CNN 输出维度与结构未调；作者称性能方差偏高，归因于自编码器结构复杂；未覆盖全部 coherence 指标。

## 可支撑的论点

- 连续嵌入空间的扩散可以当作“主题向量到可读文本”的后处理去噪器，不必改语言模型本身（表 2）。
- 本文认为，表 1 的 purity 0.4577 低于 ETM 的 0.4677，说明收益主要在 NMI 类指标，引用时不宜概括为全面领先。

## 可引用图

- 图 2（`images/96b3ac23086ced90cd30cb683206a63b9b835c698b3601ebfcab9387b4db2310.jpg`）：四个编码器与四个解码器、两级自编码器的整体结构。
- 图 3（`images/ef36fa1a56ea45222b4829ac8078654dce5b2459ce885ef6e8aaef0479561ff7.jpg`）：训练与生成两段的扩散去噪路径。

## 关联

应用。属连续扩散在 NLP 的旁支，不在 LLaDA 的掩码扩散主线；可作“扩散不只生成句子，也能处理结构化潜变量”的例子。
