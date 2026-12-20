# Wang et al. 2026 — x-Prediction Flow: Efficient Continuous Decoding for Masked Diffusion Language Models

- 目录：`data/mineru/Wang_2026_x_Prediction_Flow_Efficient_Continuous_Decoding_for_Masked_Diffusion_Language_Mo`
- 发表处：arXiv 2606.29066（预印本）
- 机构：Robert Bosch GmbH、波鸿鲁尔大学、中国科学院大学
- 类型：方法

## 问题

掩码扩散语言模型每步把每个位置的预测压成二元动作：要么提交一个 token，要么保留为 mask 并在下一步重算。作者认为这丢掉了整个预测分布的信息，尤其丢掉次优候选；提交后又不可撤销，低预算时只能过早确定，质量下降。直接把图像连续扩散搬到文本也不可行：高斯噪声对 token 没有语义，且语言的上下文依赖是不对称的。

## 方法

把 mask prediction 解释为干净状态预测（$x$-prediction）：令输入状态 $\mathbf X_{\mathrm{in}}=\mathbf t\mathbf X_0+(1-\mathbf t)\mathbf m$，用模型 argmax 得到的 token 嵌入作为 $\mathbf X_{\mathrm{pred}}$，速度场取 $(\mathbf X_{\mathrm{pred}}-\mathbf X_{\mathrm{in}})/\max(1-\mathbf t,0.05)$，再沿该方向更新。每个 token 维护自己的进度 $t_i$，步长 $\Delta t_i=a_i(1-t_i)$，$a_i$ 由置信度特征经 Beta 策略网络输出，用 GRPO 以任务奖励加完成度正则训练。另设两条离散规则：当 $c_i-t_i<-0.1$ 时回退状态，每步把最高置信 token 硬提交。全部 token 的 $t_i\ge0.9$ 即早停。对齐训练只 100 步（LLaDA 全参）或 400 步（LLaDA2.0 LoRA）。

## 数据与规模

LLaDA-8B-Instruct 与 LLaDA2.0-mini（16B）。HumanEval 生成长 512，MBPP 256，GSM8K 512。对齐数据由 Tulu3 SFT-Personas-Code 经模型自生成；策略在 MBPP 的 164 个可解问题上训练，6k 步，batch 8，每提示 8 条轨迹。评测 pass@1。

## 主结果

- 1/4 预算、HumanEval：45.12，对离散 mask prediction 的 33.54；全预算为 46.34，恢复 97%，实际只用 73/512 步，约 14% 全预算（表 1）。
- 1/4 预算、MBPP：33.00 对 21.20；GSM8K：62.02 对 59.67，平均 69 步（表 1）。
- 同 69 步下，离散 mask prediction 在 GSM8K 只有 40.26，与本文的 62.02 差 21.76 分；HumanEval 为 11.59 对 45.12（表 1，step-matched）。
- LLaDA2.0-mini：HumanEval 59.76 对 32.32，MBPP 43.80 对 31.40（表 1，1/4 预算，策略未重训）。
- 消融（HumanEval，1/4 预算）：完整 45.12；去掉硬提交 41.46；去掉回退 26.83；去掉 $x$ 对齐 17.07（表 3）。
- 与 soft masking 同权重比较：HumanEval 37.80 对 28.66，MBPP 33.80 对 23.20（表 2）。

## 作者承认的局限

原文未单列 Limitations。

## 可支撑的论点

- 低预算解码的瓶颈不只在步数，还在每步被丢弃的软信息；把提交改成可修订的连续状态，能在 1/4 预算恢复全预算的大部分精度（表 1）。
- 置信度本身不等于进度：把 $t_i$ 直接设成 $c_i$ 会过早停止，学习到的策略需要吸收这种过度乐观（附录 C.1）。
- 本文认为，这里的“连续”指嵌入状态持续演化，并非概率流 ODE；方法仍以预训练掩码模型为骨干，改动集中在解码器与轻量对齐。

## 可引用图

- 图 1（`images/2a2819d4dd05ad08a534666c7ef4c1137990d510268f757c846e479e82bba769.jpg`）：从 mask 嵌入指向预测干净状态的速度场，能说明“二元反掩码”如何变成连续更新。
- 图 2（`images/69426f228435a9d2fda08bbb8979fba8929953bfec8564d0ca71780828d8c3d7.jpg`、`images/6d582216df101105f08cd60ed7f8919f82331b81396f7d1600aa8b2e74bff6d3.jpg`）：对齐训练的 MSE 与掩码位置交叉熵，说明轻量对齐没有破坏原模型。

## 关联

扩展。它保留 LLaDA 的掩码训练目标，批评标准 mask-predict 解码的二元提交，属于主线上的解码器改造；与 Fast-dLLM 的并行解码、dLLM-Cache 的缓存策略在不同层面处理同一预算问题。
