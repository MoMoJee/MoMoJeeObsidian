# Sahoo et al. 2024 — Simple and Effective Masked Diffusion Language Models

- 目录：`data/mineru/Simple_and_Effective_Masked_Diffusion_Language_Models`
- 发表处：NeurIPS 2024
- 机构：Cornell Tech
- 类型：方法（掩码扩散的似然目标与实现）

## 问题

离散扩散在语言建模上的似然一直落后自回归（AR）模型，此前多把这归因于范式本身。作者认为一部分差距来自目标函数的写法与工程实现：D3PM 的通用目标要materialize完整转移矩阵、数值不稳；SEDD 需要连续时间马尔可夫链与 score 理论，门槛高且实现复杂。他们要问的是，只做掩码、把目标写简单，能否把差距压到可接受范围。

## 方法

前向过程按 $\alpha_t$ 把每个 token 独立替换为 [MASK]，$t=1$ 时全掩码。反向用 SUBS 参数化：把 [MASK] 的 logit 置 $-\infty$，已解掩位置直接搬运输入，因此模型只需预测被掩位置。由此把 NELBO 化为加权掩码语言建模损失的积分（式 10、式 11），权重为 $|\alpha_t'|/(1-\alpha_t)$；作者称之为 Rao-Blackwellized，因为 $x_\theta$ 与 mask 的内积被解析地置零，方差下降。该目标仍是对数似然的下界。采样从全掩码开始，按 $s/t$ 比例保留掩码；由于网络可做成时间无关，重复步可复用缓存省一次前向。半自回归（SAR）解码把已生成尾部当干净前缀，续写任意长度。

## 数据与规模

LM1B：110M 参数，context 128，33B / 327B token；OWT：110M（GPT-2 small 量级），context 1024，262B token；DNA：Caduceus 467K 参数。优化器 AdamW，batch 512。硬件为 8×3090 / A6000 / A100 / H100，最大的 OWT 模型在 8×A100 上约两周。

## 主结果

- LM1B（表 1）：同看 33B token，MDLM PPL ≤27.04，SEDD ≤32.79，重训 AR 22.32；训到 327B token 时 MDLM ≤23.00，AR 20.86，作者称距 AR 约 14%。
- OWT（表 2，262B token）：MDLM ≤23.21，SEDD ≤24.10，AR 17.54。
- 零样本（表 3，524B token）：PTB 95.26（AR 82.05，SEDD 100.09）；Lambada 47.52（AR 51.28，SEDD 49.86）；Pubmed 41.89（AR 49.01）。Lambada 与两个科学论文子集上优于 AR。
- 消融（表 8）：去掉 carry-over 升到 28.56，离散 $T=1000$ 为 27.19，连续时间 27.04；去 zero-masking 几乎不变（28.51）。
- SAR（表 5）：2048 token 生成 PPL 27.18、89.3 秒，SSD-LM 为 35.43、2473.9 秒。

## 作者承认的局限

未单列 Limitations 小节，结论只写"承担语言建模本身的风险与机会"。正文提到推理端增大 $T$ 可继续改善似然（表 11），以及采样式 PPL 受样本多样性影响，但这些不是作为局限陈述的。跨论文引用时，表 1、表 2 的 AR 基线是作者同预算重训版本，不是各家最强 checkpoint。

## 可支撑的论点

- 掩码扩散的连续时间 NELBO 可以写成 $1/t$ 型权重（此处为 $|\alpha_t'|/(1-\alpha_t)$）的掩码交叉熵积分，无需 CTMC 或 score 理论（式 10、11）。
- 同一目标既能训练生成模型，也能微调 BERT 式编码器，且 GLUE 平均分不降（表 4：81.62→82.06）。
- 本文认为，LLaDA 的 $1/t$ 加权损失正是这一族目标的实例，因此把 MDLM 当作 LLaDA 目标函数的直接来源更准确，而不是当作"另一个扩散基线"。

## 可引用图

- 图 1（`images/06b9f619ef50590170ff5706a483b06edaaa2fab7cad74e5a36549002f5a841a.jpg`）：左为加权 MLM 目标的示意，右上对比 MLM 与 MDM 的生成能力，右下给 LM1B 的 PPL，适合做"目标函数如何统一 BERT 与扩散"的说明图。
- 图 3（`images/bb6835dcbc2d857c89066cb41c42d07d58fa9022925bd04915cffa3f9f3a9cf7.jpg`）：OWT 上 1M 步的训练 NLL 曲线，MDLM 明显低于 SEDD，可说明 Rao-Blackwell 化带来的方差与收敛优势。

## 关联

前史。它给出 LLaDA 直接沿用的两个部件：$1/t$ 权重掩码交叉熵目标、以及"块式/半自回归"解码的可行做法；LLaDA 论文把式 3、式 4 的上界论证追溯到此线与 MD4。
