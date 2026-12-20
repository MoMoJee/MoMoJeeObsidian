# Yu et al. 2026 — DSL-LLaDA: Scaling Continuous Denoising to 8B Masked Diffusion LMs

- 目录：`data/mineru/Yu_2026_DSL_LLaDA_Scaling_Continuous_Denoising_to_8B_Masked_Diffusion_LMs`
- 发表处：原文未标注会议信息（arXiv 预印本版式）
- 机构：加州大学河滨分校、佐治亚理工学院、微软
- 类型：方法（把掩码扩散改造成连续去噪）

## 问题

掩码扩散在低步数下有“长度—质量”两难：固定步数预算时，要么早停得到短而通顺的输出，要么拉长但陷入重复。根因是每步按位置独立地从边缘分布采样并硬提交，一次提交的位置越多，忽略 token 间相关性的代价越大。连续去噪可以让所有位置在嵌入空间里联合演化、最后一步才落成 token，但从零训练一个大规模连续扩散语言模型仍是开放问题。

## 方法

不改骨架，只做轻量适配。给每个位置采一个信噪比 $\gamma_i\ge0$，在单位球上的噪声嵌入 $e_v$ 上构造 $z_i=\gamma_i e_{x_i}+\sqrt{\gamma_i}\epsilon_i$（$\gamma_i=0$ 等价于全掩码）。再用可学温度的 softmax 转换器把 $z_i$ 映回输入空间：
$h_i=\mathrm{softmax}(\beta z_i^\top W_{\mathrm{token}}^\top+b^\top)W_{\mathrm{backbone}}$，
其中 $W_{\mathrm{token}}$ 是新的 100 维噪声嵌入表，$W_{\mathrm{backbone}}$ 由预训练输入嵌入初始化。训练目标仍是原始 token 的交叉熵，只换输入状态。采样走 SDE $dz_i=\hat x_i(z)dt+dW_i$，用 Heun 步推进归一化状态 $y_i=z_i/\gamma_i$，每步由 top-$M=512$ 的 token 概率加权得到干净嵌入估计 $\hat e_i$，最后一步才取 argmax；条件生成时 context 位置始终钳在干净嵌入上。

## 数据与规模

骨干为 LLaDA-8B-Instruct，在 FineWeb-Edu 上继续预训练 1000 步，$\beta=1$，噪声嵌入随机初始化。训练用 8×A100-80GB、DeepSpeed ZeRO-2、bf16。评测：WikiText-103 取 100 条做污染与纠错探针；开放生成 200 条指令（生成长度 256，另测 512/1024）；零样本摘要用 XSum、CNN/DailyMail、PubMed、arXiv 各 1000 条（seed 42）。对照为原版 LLaDA、长度受控的 LLaDA$^\star$、同算力 MDM-CPT 与 XDLM、推理期 ReMDM。

## 主结果

- 表 1（随机 token 污染，单次前向）：DSL 在 10%/30%/50% 污染下 Fix 为 64.3/48.5/21.5，Clean 为 99.0/98.7/98.1；XDLM Fix 更高（70.8/55.7/33.3）但 Clean 掉到 82.0/71.0/45.7；LLaDA 的 Fix 只有 13.1/5.9/1.1。
- 表 2（ROUGE-1，NFE=16）：XSum 30.4 对 LLaDA 29.0，CNN/DM 33.0 对 28.2，PubMed 32.2 对 20.2，arXiv 28.6 对 16.2；NFE=8 时四组全胜。
- 表 2（NFE=64，长参考）：PubMed 39.5 对 LLaDA 42.2、arXiv 34.9 对 40.8，长文上被反超。
- 图 3：NFE≤32 时 DSL-SDE 重复率低于 9%，长度受控的离散基线在 NFE≤16 超过 60%，原版 LLaDA 只靠早停（输出少于 60 词）避免重复；NFE=64 困惑度 5.1、重复率 3.7%，NFE=128 困惑度 4.5 对 LLaDA+EOS 的 6.7。
- 长文：512 token 时离散变体重复率超 68%、DSL 迭代去掩 43%、SDE 11%；1024 token 时 SDE 升到 28%（第 4.2 节）。

## 作者承认的局限

Limitations 明写：只在 LLaDA-8B 上验证，其他掩码扩散模型与规模未测；SDE 对转换器锐度敏感，$\beta=1$ 最好，更大就退化；评测限于有锚点的生成，开放创作退化率 24%（摘要任务 ≤4%）；长参考、高 NFE 下原版 LLaDA 追平或超过 SDE；不声称与同规模自回归持平；人工评测留待未来。

## 可支撑的论点

- 8B 掩码扩散只需 1000 步连续噪声适配，就能在 ≤16 次前向时把摘要 ROUGE-1 全面推到离散基线之上（表 2）。
- 本文认为，起作用的是“训练时见过连续噪声”，而不是多训了 1000 步：同算力的 MDM-CPT 曲线几乎与 LLaDA 重合，XDLM 虽也见过污染但会改坏干净 token（表 1、图 2）。这为“掩码扩散的少步缺陷是训练分布问题”提供了较强的因果证据。

## 可引用图

- 图 1（`images/90f9cd35d4972a640e3460648e1b36231d2626bfb72e751255d9e2b59953883f.jpg`）：上为二值掩码，下为连续噪声的三段状态（未知/不可靠/清晰），说明软掩码。
- 图 2（`images/abd4bb852db29087ec1da9f6b73d66993790ea653baafc350973d85b1cbb74f4.jpg`）：污染比例与掩码位置准确率，含“见过噪声/只见过掩码”两组曲线。
- 图 3（`images/0720aec5ea1985b68f747ab99a697dd14d28ead812c00f28b118c62a9d58d940.jpg`、`images/86cbc312faba660e1565857e911d2bd65c4d0ef2e7b2923bca5f53349bed3f9d.jpg`、`images/590a9754bf60f669986acfea85de875a9c5312bdf5ac09d6f3969ed3ad63ff4d.jpg`）：流畅度、重复率、输出长度三联图，直接展示低 NFE 失效模式。

## 关联

扩展。它把 LLaDA-8B 从“二值掩码 + 迭代去掩”改造成“连续噪声 + SDE”，是主线把离散扩散与连续去噪接起来的一次工程验证；与 RADD 的“模型其实在学干净数据条件分布”在观点上呼应。
