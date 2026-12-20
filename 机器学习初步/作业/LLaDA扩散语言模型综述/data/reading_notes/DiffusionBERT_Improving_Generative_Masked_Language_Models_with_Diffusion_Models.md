# He et al. 2023 — DiffusionBERT: Improving Generative Masked Language Models with Diffusion Models

- 目录：`data/mineru/DiffusionBERT_Improving_Generative_Masked_Language_Models_with_Diffusion_Models`
- 发表处：ACL 2023
- 机构：复旦大学计算机科学学院、上海市智能信息处理重点实验室
- 类型：方法

## 问题

连续扩散要先嵌入再舍入；离散扩散（如 D3PM）从头训练、收敛慢，也没有利用预训练语言模型。BERT 的掩码去噪预训练与吸收态扩散同源，但此前没人把 BERT 直接当作扩散的反向去噪器。

## 方法

采用带吸收态的转移矩阵（式 6）：每个 token 保持不变或变为 [MASK]，前向最终收敛到全掩码序列；反向由 BERT 一次预测所有掩码位。核心改动是 spindle 噪声计划：按 token 在训练语料中的频率估计信息量，让高信息 token 更早被掩码、低信息 token 更晚被掩码，使每步被破坏的信息量大致均匀（式 9–12）。该计划依赖 $\mathbf{x}_0$，前向因此非马尔可夫，但训练目标不变。比较逐层嵌入、前缀嵌入与不注入，最好的是不注入（time-agnostic decoding）。

## 数据与规模

BERT-base-uncased，约 110M 参数；LM1B 约 3000 万句、词表约 793k；条件任务用 Quasar-T 构造的问句生成集与 QQP（14.7 万训练对）。序列长 64、扩散步 2048，推理用 DDIM 共 128 次迭代；4 张 A100；条件任务 100K 步。

## 主结果

- 表 1：DiffusionBERT（spindle + 不注入时间步）困惑度 63.78、BLEU 0.4358、Self-BLEU 0.2151；D3PM 82.34 / 0.3897，Diffusion-LM 118.62 / 0.3553，BERT-Mouth 142.89 / 0.2867。
- spindle 使困惑度相对下降 19%（DiffusionBERT）与 5.8%（D3PM）。
- 训练步数只需 D3PM 的 40%、DiffuSeq 的 20%。
- 表 2 问句生成：BLEU 0.0971、Self-BLEU 0.0703、Div-4 0.9372；DiffuSeq 为 0.1731 / 0.2789 / 0.8103。释义任务 BLEU 0.2420 对 0.2413，Self-BLEU 0.1504 对 0.2732。

## 作者承认的局限

采样效率仍落后微调后的 GPT；长度较大时会出现不连贯句子；条件生成用 MBR 采样多条，单批时间是数倍。

## 可支撑的论点

- 吸收态离散扩散可直接以 BERT 为骨干，无额外参数，且去掉时间步条件后效果更好（表 1）。
- 本文认为，spindle 说明噪声计划会改变收敛速度与生成质量；LLaDA 用整句共享的固定 $t$ 掩码，未保留逐 token 的信息量差异，这是可回访的设计空间。

## 可引用图

- 图 1（`images/ffca7c09cce067d3917a7a2a7f4dda67f7895cdae8ba09fc6f56f39691b93834.jpg`、`images/a182714d30afccbb0357dbe99796cc46fee070371b4b25f3fe82bd004bc1e62c.jpg`）：BERT 作骨干、不做时间条件、前向非马尔可夫的差异。
- 图 2（`images/e36f876b0e7d804a1511c97ab518a206881cc3ca22f1656166df64fa99cdbf42.jpg`）：不同信息量 token 的掩码曲线。
- 图 3（`images/5680bb92b57c61da1969ef1cfe91d22887cc94a8c77e894912a7e03fdc57993e.jpg`）：BLEU 与多样性的帕累托前沿。

## 关联

前史。它给 LLaDA 的先例是：掩码扩散可直接复用预训练双向 Transformer，时间步可以省略，逐 token 噪声计划会影响收敛与质量。LLaDA 把“BERT 式掩码恢复”扩展成从零预训练的生成模型。
