# Shi et al. 2024 — Simplified and Generalized Masked Diffusion for Discrete Data

- 目录：`data/mineru/Simplified_and_Generalized_Masked_Diffusion_for_Discrete_Data`
- 发表处：NeurIPS 2024
- 机构：Google DeepMind
- 类型：方法（目标函数、schedule 理论与推广）

## 问题

掩码（吸收态）扩散的论文各写一套目标，公式复杂、视角之间（D3PM 的转移矩阵、CTMC 的 rate matrix、score 参数化）关系不清，导致参数化次优、训练不稳，还要靠临时补丁。作者要一个足够简单、能解释已有方法差异、并能推广到非均匀掩码率的框架。

## 方法

单 token 前向每一步以 $\beta_i$ 跳到 [MASK]，$Q_i=(1-\beta_i)I+\beta_i\mathbf{1}e_m^\top$，连续极限得 $\bar Q(t)=\alpha_t I+(1-\alpha_t)\mathbf 1e_m^\top$，$\alpha_t=\exp(-\int_0^t\beta)$（式 1）。反向用均值参数化 $p_\theta(x_s|x_t)=q(x_s|x_t,\mu_\theta)$，只在掩码位置产生交叉熵，取 $T\to\infty$ 得

$$\mathcal L_\infty=\int_0^1\frac{\alpha_t'}{1-\alpha_t}\mathbb E\big[\delta_{x_t,m}\,x_0^\top\log\mu_\theta\big]dt$$（式 4、5）。

对 log-SNR 换元后，$\alpha_t$ 只经端点进入损失，说明损失对 schedule 形式不变、只影响方差。作者据此比较线性、几何、cosine 三种 schedule 与采样网格（图 1）。进一步令 $\alpha_t$ 为逐 token 向量（对角矩阵），得 GenMD4（式 12），用 REINFORCE leave-one-out 估计 $w_i$ 的梯度。作者还证明 score 参数化与均值参数化在掩码态下只差 $\alpha_t/(1-\alpha_t)$ 的缩放（命题 1），并指出把 score 当无约束网络会破坏前向—反向一致性。

## 数据与规模

文本：GPT-2 small / medium 规模，OpenWebText，与 SEDD 同 tokenizer（约 50k 词表）；text8 用 12 层、hidden 784、序列 256、1M 步、batch 512，16 块 TPU-v5e 不到一天。图像：CIFAR-10 28M、ImageNet 64×64 198M，各 2M 步，分别用 32 块与 256 块 TPU-v5e。

## 主结果

- 零样本 PPL（表 1，small）：WikiText2 ≤34.94，SEDD 复现 ≤38.94、原报告 ≤41.84，GPT-2(WebText) 42.43；PTB ≤102.26，SEDD ≤107.54；LAMBADA 48.43，略差于 GPT-2 的 45.04。
- medium：WikiText2 ≤25.84，SEDD ≤31.04；PTB ≤66.07，SEDD ≤87.12；五项中四项优于 GPT-2（表 1）。
- text8 BPC（表 2）：MD4 1.37，GenMD4 1.34；AR Transformer 1.23，Discrete Flow 1.23。
- 像素建模（表 3）：CIFAR-10 2.75 BPD（28M），优于 PixelCNN++ 2.92；ImageNet 64×64 3.40 BPD（198M），与 4× 大的 Perceiver AR 持平。
- OWT 验证集（附表 5）：small 22.13（SEDD 复现 24.10）、medium 16.64；GenMD4 small 21.80。
- 采样与 schedule（图 2 左、附表 6）：把 schedule 换成 cosine，或给线性模型配 cosine 网格，ImageNet 64×64 的 FID 从 72.94 降到约 18（$T=256$）。

## 作者承认的局限

结论列出三条：text8 上仍不如 AR，作者猜 AR 只需学一个生成顺序、更能利用容量；GenMD4 容易过拟合数据统计，零样本迁移不如简单版；state-dependent schedule 的推理更难。正文另提到用 ELBO 当文本生成质量指标不可靠（样本多样性可压低 PPL），故把生成 PPL 放进附录。

## 可支撑的论点

- 连续时间掩码扩散的 ELBO 就是加权交叉熵的积分，权重由 schedule 决定；换 schedule 不改变最优解，只改变方差与采样行为（式 4 后的 SNR 论证、图 2）。
- 逐 token 的掩码率（GenMD4）能在似然上再降一截（text8 1.37→1.34 BPC），但代价是过拟合与推理复杂（表 2、结论）。
- 本文认为，这一 schedule 不变性正好解释 LLaDA 为何用简单线性掩码率也能成立：掩码率不是性能的根变量，噪声日程与采样离散化才是。

## 可引用图

- 图 1（`images/6ac78f3f869bf5e8f16aed365e13155f65e4584c05114b351b5f8c1fd9c0e953.jpg`）：左为各文献的 $\alpha_t$，右为对应的交叉熵权重，是解释"掩码率如何变成损失权重"的最直接一张。
- 图 3（`images/d99178770791458913638342196cec163deee6af1f33dda7543cf3561ffac970.jpg`）：1024 token 样本的逐步解掩过程，用绿/黄/红标出不同阶段的解掩位置，可说明并行去噪的时间结构。
- 图 2 右（`images/845dc7306b2b49ac2ea53cbd5f76cf7d00b743dd77c6e70bfb48457e8e626bd7.jpg`）：每步解掩 token 数随步数的分布，线性与 cosine 对比，支撑"cosine 减少同步冲突"的解释。

## 关联

前史。与 MDLM 同年、同结论（简化 ELBO 为加权交叉熵），补充的是 schedule 的一般性与逐 token 掩码率；LLaDA 的式 3、式 4 与 $1/t$ 权重可从这条线直接读出。
