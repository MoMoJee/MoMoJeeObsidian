# Nam et al. 2026 — DLLM-JEPA: Joint Embedding Predictive Architectures for Masked Diffusion Language Models

- 目录：`data/mineru/Nam_2026_DLLM_JEPA_Joint_Embedding_Predictive_Architectures_for_Masked_Diffusion_Language_`
- 发表处：arXiv:2606.00091（2026，预印本）
- 机构：未报告
- 类型：方法（在已有掩码扩散模型上做表示层微调）

## 问题

JEPA 此前主要用于自回归语言模型，需要成对的两种视图，并且两次带梯度的前向使训练算力约为普通微调的两倍。LLM-JEPA 依赖 text–code 这类天然配对数据，换到普通文本就没有视图可用。作者要把 JEPA 装进掩码扩散模型，利用同一输入的不同掩码率自动造出两个视图。

## 方法

从同一条干净序列 $x_0$ 出发，取 $t_L=0.2$ 得到上下文视图、$t_H=0.7$ 得到目标视图，不需要成对语料。在线主干对上下文视图做一次带梯度前向，同时输出扩散 logits 和 mean-pool 后的 $z_{t_L}$；EMA 副本（$\tau=0.996$，no grad）编码目标视图得到 $z_{t_H}$。一个 $k$ 层 Transformer predictor 把 $z_{t_L}$ 映射为 $\hat z_{t_H}$，用余弦距离作 JEPA 损失，总损失为 $\mathcal L_{\text{diff}}+\lambda\mathcal L_{\text{JEPA}}$。按表 1 记账，每步 4F，比 LLM-JEPA 的 6F 少 33%。微调 2 个 epoch，不重新预训练。

## 数据与规模

LLaDA-8B 与 Dream-7B 两个主干。四个任务：Django 18,805 对、Spider 7,000 对、NL-RX-SYNTH 10,000 对、GSM8K 7,473 题；另有 Wikitext-103 验证集与 MMLU 500 题分层子集。8×A100 80GB，全部实验约 800 A100 小时；4-shot、128 步去噪、block 128、生成长度 256 或 512。

## 主结果

- 表 2（4-shot，每格取任务最优 $\lambda,k$）：LLaDA-8B GSM8K 42.61→61.33（+18.73），NL-RX 47.50→58.20，Spider 35.40→39.36，Django 74.40→75.40；Dream-7B GSM8K 34.87→46.25（+11.38）。
- 表 3（Wide-t，LLaDA-8B GSM8K 0-shot）：基线 65.23±0.93，DLLM-JEPA 67.07±0.41，Wikitext 扩散损失相对基座 −0.0017；L2 参数锚定 65.18±0.87，Δloss −0.0007。
- 表 10（3 seeds，激进配置 4-shot）：GSM8K 55.14±8.90→58.12±3.91（+2.98），种子方差从 ±8.90 收到 ±3.91。
- 图 2：GSM8K 上隐藏状态漂移为基线的 1.36×（激进）与 3.60×（Wide-t），但 Wikitext 功能遗忘降低 43–58%；Dream-7B 漂移比 1.28×。
- 表 4：MMLU 基座 57.40，基线 57.93±0.42，DLLM-JEPA 57.53±0.23。

## 作者承认的局限

L1：不与 LLM-JEPA 做同条件对比，两者注意力基底不同，无法干净归因。L2：保基座结论主要靠 Wikitext，Wide-t 行只剩一个可用种子，绝对差值很小；MMLU 只作“无灾难遗忘”检查。L3：漂移与分层结论只有 3 个种子，两个配置是示例性工作点，未做完整 $(\mathrm{lr},t_L,t_H)$ 扫描，只测 7–8B 微调，未测预训练与其他规模。

## 可支撑的论点

- 掩码扩散的双向注意力可以把 JEPA 的视图构造变成“同一输入、不同噪声水平”，从而去掉成对数据并省下 33% 训练 FLOPs（表 1、图 1）。
- 表示层目标改变的是漂移方向而非漂移量：漂移更大、功能遗忘反而更小（图 2）。
- 本文认为，表 2 每格按任务挑 $(\lambda,k)$，LLaDA-8B Spider 与 Dream-7B 的 Spider/NL-RX 还是单种子，+18.73 这类数字应写成“该配置下的一次结果”，不宜当作稳定增益。

## 可引用图

- 图 1（`images/43662e5261214e68ab7425b0fc0b407abfa171efe63bd0f73958331c10fe2613.jpg`）：单输入经两种掩码率构造上下文/目标视图，EMA 目标与 predictor 的训练流程。
- 图 2（`images/d25ec3166f79e141a0f4198f68ffbf93e341240b4ab6c5768ae5f321fa0d9fc6.jpg`、`images/f1b91be0d12734dbd2a2ff807e507459d6f51defc439b4cf888276f9a271a5fe.jpg`、`images/beea88a52b88d351b1bb8aae56f23de50ff9464792ce3b770a1c3d1a6225c506.jpg`、`images/150c8650ea150988f343327b7d2f28a99629122d4f906dc5c9fa2b2166d65b41.jpg`）：逐层漂移、跨任务漂移比、功能遗忘与分层放大。

## 关联

扩展。它不改进 LLaDA 的扩散目标或采样器，而是在 LLaDA-8B/Dream-7B 的微调阶段加入表示学习目标，属于主线之后的“训练目标外延”。
