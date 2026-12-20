# Zhou et al. 2023 — Diffusion-NAT: Self-Prompting Discrete Diffusion for Non-Autoregressive Text Generation

- 目录：`data/mineru/Diffusion_NAT_Self_Prompting_Discrete_Diffusion_for_Non_Autoregressive_Text_Generation`
- 发表处：EMNLP 2023
- 机构：中国人民大学信息学院、高瓴人工智能学院
- 类型：方法

## 问题

连续扩散做非自回归文本生成要额外舍入并加对应损失，模型更依赖训练步数与数据；它与 BART 这类预训练模型不兼容，强接会掉点。离散扩散更适合文本，但还没人把它与预训练模型、非自回归解码统一起来。

## 方法

以 BART 为骨干，把 [MASK] 设为吸收态，前向按转移矩阵逐步把 token 换成 [MASK]（式 8），反向等价于一次非自回归掩码恢复（式 6）。相应改写 BART 解码：输入带掩码的目标串与条件，一次恢复所有掩码位（式 7）。训练不预测噪声，直接预测干净 token（式 10），与 BART 的掩码填充预训练一致；同时去掉时间步嵌入，让模型靠 [MASK] 数量推断噪声水平。另提出迭代自提示：把上一轮估计的 $\hat{Y}_0$ 拼在条件前，重复 $K$ 轮改写（式 11–12），训练时以 50% 概率关闭该分支。推理可用 DDIM 减少步数。

## 数据与规模

BART 量级骨干，未额外引入参数。评测 7 个数据集：PersonaChat、DailyDialog、XSUM、SQuAD v1.1、MSNews、MSQG、CoQA。延迟在单张 RTX 3090-24G、batch size 1 下测量。

## 主结果

- 表 2 PersonaChat：BLEU-2 37.66、Distinct-2 26.20；ELMER 23.99 / 24.96，BART 39.36 / 6.10；综合分 27.90 对 BART 23.54。
- 表 2 DailyDialog：BLEU-2 62.68 对 BART 49.59；表 4 MSNews ROUGE-L 44.2 对 38.3；CoQA F1 65.4 对 64.6。
- 表 6：2 步 19.1 ms、BLEU-2 30.82；100 步 267.5 ms、37.66；BART 253.6 ms、39.36，ELMER 13.8 ms、23.99。
- 表 7 消融：去自提示 37.19，去预训练模型 35.33，加回时间步嵌入 33.80，BART 换 RoBERTa 32.17。
- 表 5 人评：流畅度 4.29（BART 4.32）、信息量 4.57（ELMER 4.49）、相关性 3.19（BART 3.47）。

## 作者承认的局限

推理延迟高于自回归；DDIM 减步会掉性能；BART 预训练语料的偏差会带入生成。

## 可支撑的论点

- 吸收态离散扩散可以完全复用预训练掩码语言模型，不增加新参数，说明“掩码恢复”与“扩散去噪”可以是同一个任务（4.1 节、表 7）。
- 本文认为，去掉时间步嵌入、改由掩码比例隐式编码噪声，是 LLaDA 这类无时间条件掩码扩散的直接工程先例。

## 可引用图

- 图 1（`images/d08eee042c7031101234005454065f0e57addb8ea499b9ed48cb04babe3169bc.jpg`）：BART 编码器、掩码目标串与自提示条件的流程。
- 图 2（`images/d27393a1f685a761be2f023f3d468b65480ba7e3827264522308fd7733e84788.jpg`、`images/2399ff2829f2244999b7da6e38ac4b3a9b501b9253c2890cfa5edcdf898ce72c.jpg`）：BLEU-2 与 Distinct-2 随训练步数的变化。

## 关联

前史。它给 LLaDA 三块先例：双向预训练模型直接充当离散扩散去噪器、以 [MASK] 吸收态统一训练目标、去掉时间步条件。LLaDA 把这套做法从有监督文本到文本任务推到从零预训练。
