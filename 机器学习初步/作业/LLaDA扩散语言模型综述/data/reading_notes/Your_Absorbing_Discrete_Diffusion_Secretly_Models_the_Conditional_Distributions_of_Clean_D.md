# Ou et al. 2025 — Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data

- 目录：`data/mineru/Your_Absorbing_Discrete_Diffusion_Secretly_Models_the_Conditional_Distributions_of_Clean_D`
- 发表处：ICLR 2025（PDF 首页标注）
- 机构：中国人民大学高瓴人工智能学院、华为诺亚方舟实验室
- 类型：方法（理论 + 参数化与采样）

## 问题

掩码（吸收态）扩散要估计的核心量是相邻状态边缘概率之比，即 concrete score。SEDD 在实践中用一个“scaling trick”把分数网络输出除以一个随时间变化的因子，效果明显但理论原因不明；同时，分数网络被迫显式依赖时间 $t$，采样步数也很难压下来。

## 方法

定理 1 给出关键分解：当当前位置是 [M] 时，concrete score 可写成
$\frac{p_t(\dots\hat x^i\dots)}{p_t(\dots x^i\dots)}=\frac{e^{-\bar\sigma(t)}}{1-e^{-\bar\sigma(t)}}\,p_0(\hat x^i\mid x_t^{\mathrm{UM}})$，
即“时间标量 × 干净数据上的条件分布”。这正好解释了 scaling trick：它把时间因子从网络里剥离，网络只需学与时间无关的 $p_0$。据此提出 RADD，直接删掉时间条件输入，用 $c_\theta(x_t)$ 输出干净 token 的条件分布（式 3），结构回到类似标准 GPT 加 softmax。第二个结果是缓存：吸收态过程里一个 token 一旦去掩就不再变，整条序列最多只有 $d$ 次变化，序列未变的步可复用上一步输出，得到解析的期望函数调用数 $\mathrm{E\text{-}NFE}(n)=n(1-(1-1/n)^l)$（式 4）。定理 2 进一步把 DSE 损失、t-DCE、λ-DCE 与任意阶自回归（AO-ARM）目标串成等价链（式 3.7）。

## 数据与规模

OpenWebText，序列打包成等长块，log-linear 噪声调度。small 与 medium 两档，参数量原文未报告（比同档 SEDD 少，因为去掉时间条件）。主表为 400K 迭代，约 105B token；附录把 small 延到 1000K 迭代（约 262B token）。OWT 全量只有约 9B token，等于多轮重复。batch 512，warmup 2500 步；采样计时在单张 24GB 加速卡上，batch 上限 8。评测为 LAMBADA、WikiText2、PTB、WikiText103、1B Word 五个零样本困惑度。

## 主结果

- 表 1（small，400K 迭代）：RADD-λ-DCE 为 51.70/39.98/107.85/37.98/72.99，RADD-DSE 为 49.57/38.83/111.74/37.46/72.35；SEDD-Scale 为 50.92/41.84/114.24/40.62/79.29。RADD-DSE 五项全部更低，λ-DCE 只在 LAMBADA 略高。
- 表 2（medium）：RADD-DSE 42.30/29.17/75.16/28.03/57.45，SEDD-Scale 42.77/31.04/87.12/29.98/61.19；PTB 从 87.12 降到 75.16，五项均为扩散模型最好，但 GPT-2 仍为 35.66/31.80/123.14/31.39/55.72，差距没有消除。
- 表 2 同时给出未加 scaling 的 SEDD-Unscale（medium：44.60/34.85/93.26/32.97/67.91），scaled 版本全面更好，与定理 1 的预测一致。
- 图 1a：E-NFEs 理论曲线与实测点吻合，采样步数越大，缓存省下的调用越多；图 1b 显示同困惑度下 RADD 用时更短。
- 表 5：同 batch、同步数下 RADD-medium 的平均单样本生成时间一致低于 SEDD-medium，batch 越大差距越明显。

## 作者承认的局限

Limitations 明写两条：只做到 GPT-2 规模，扩大规模的效果未知；只能生成长度固定的整段输出，不像自回归可以变长，限制了部分应用。

## 可支撑的论点

- 掩码扩散的 $1/t$ 加权与“网络输出干净 token 条件概率”是同一件事的两种写法，LLaDA 式训练目标因此可以理解为任意阶自回归目标的期望（定理 1、定理 2）。
- 本文认为，这篇是理解 LLaDA 损失函数最直接的入口：它把“为什么除以 $t$”从工程技巧变成解析结论，也说明掩码扩散与 AO-ARM 在目标函数层面并非两条互斥路线。

## 可引用图

- 图 1（`images/c50d8615f0d4cf88a454ee9174d0586ac02faa6e0ec196c6fd6dc00463ee78d7.jpg`）：RADD 与 SEDD 的结构对比，只有 [M] 列的概率有意义。
- 图 1a、1b（`images/f42fc4bdfb746ccc2c29a28d21cbf3b29a55450ecb983d2b9078e98b3b8ee869.jpg`、`images/22d5093c01b3139cca0ccf304995bba63e4247969cc6a3fb26bfa089d09aa209.jpg`）：期望函数调用数与困惑度-时间曲线，说明缓存的实际收益。

## 关联

前史。它发表于 ICLR 2025，早于 LLaDA 的 8B 规模验证，只做到 GPT-2，却给出了 LLaDA 所用掩码目标的理论解释；在综述里适合放在“为什么 $1/t$ 有效”这一节。
