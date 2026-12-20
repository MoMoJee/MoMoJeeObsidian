# Xie et al. 2025 — Advancing Reasoning in Diffusion Language Models with Denoising Process Rewards

- 目录：`data/mineru/Advancing_Reasoning_in_Diffusion_Language_Models_with_Denoising_Process_Rewards`
- 发表处：arXiv 预印本（原文未标注会议）
- 机构：卡内基梅隆大学、MBZUAI
- 类型：方法（扩散语言模型的强化学习后训练）

## 问题

掩码扩散语言模型的强化学习多沿用 diffu-GRPO 的结果奖励，只看最终答案是否正确。中间去噪步缺少监督，常被用在重复或空泛内容上；即使答对，推理过程也可能与答案脱节。把自回归的 PRM 直接搬到扩散模型又会遇到部分掩码状态、奖励攻击与显存开销。

## 方法

作者提出 denoising process reward（DPR）。把去噪轨迹切成区间，从两个端点 $x_{t_1}$、$x_{t_2}$ 分别续写 $N$ 条，比较最终答案正确率，差值作为该区间的过程奖励（式 4）。实际估计固定 $t_2=T$，只随机采一个 $t_1$，复用 GRPO 已有的完整 rollout，只多一条中间状态续写（式 5）。奖励通过 $A_i^{total}=A_i+\mathbf{1}[A_i>0]R_{process}$ 并入优势（式 6），只上调答对样本的梯度。基础算法为 diffu-GRPO 的 mean-field GRPO。

## 数据与规模

在 LLaDA-8B-Instruct 上用 LoRA 训练，rank 128、4-bit；每个问题 6 条 rollout，温度 0.9，每步 12 次更新，每个数据集 72 小时、8 张 GPU。数据：GSM8K 7,374/1,319，MATH 7,500/500，COUNTDOWN 490K/256，SUDOKU 256；序列长度 128/256/512。

## 主结果

- 表 1，COUNTDOWN 长度 512：56.3，diffu-GRPO 37.1，LLaDA 16.0；GSM8K 长度 256：82.2 对 79.8；SUDOKU 长度 256：20.3 对 12.9；MATH 长度 256：40.0 对 37.2。
- MATH 长度 128 为 32.0，低于 diffu-GRPO 的 33.2；作者归因于 MATH 难度与统一的 LoRA 设置，表 1。
- 表 3，长度 128、64 步去噪，在第 32 步一次性解掩码：COUNTDOWN 27.34 对 diffu-GRPO 6.64，GSM8K 30.86 对 24.26。
- 表 4，COUNTDOWN 三个长度：Ours 51.6/52.0/56.3，训练 3.42 秒/迭代；diffu-GRPO 33.2/31.3/37.1，3.19 秒/迭代；PRM 基线 7.58 秒/迭代。

## 作者承认的局限

方法依赖 diffu-GRPO 的 mean-field 假设，把 token 预测视为条件独立，忽略 token 间依赖；换成更精确的似然估计会显著增加算力。式 4 的完整 DPR 与式 5 的 $t_2=T$ 估计之间存在偏差，可能带来偏置和偶发失败。

## 可支撑的论点

- 过程级奖励在 COUNTDOWN、SUDOKU 上的增益远大于 GSM8K，说明受益于中间步骤可被清晰评价的任务（表 1、表 3）。
- 本文认为，表 5 显示把奖励缩放从 1.0 提高到 1.5–2.0 后 COUNTDOWN 还能继续上升，主表固定 1.0 并未取到最优，引用“方法上限”时应保留这一点。

## 可引用图

- 图 1（`images/7ae52cc679de65db2cea21c271f81d8cceb983caab2875e070f676aef50aa3b5.jpg`）：结果奖励下中间步空转、最终答案不稳的失败模式，适合说明研究动机。
- 图 2（`images/4a6da9095beedfdc050c2f0856086e1eb46f376afd09ce2b25f6a7f29115fc8c.jpg`）：从两个时间点续写并比较答案正确率，直接画出 DPR 的估计方式。

## 关联

扩展。它在 LLaDA 上用过程奖励改造 diffu-GRPO，属于主线的强化学习后训练扩展。
