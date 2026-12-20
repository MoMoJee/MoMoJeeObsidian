# Zhu et al. 2025 · LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models

- 目录：`data/mineru/Zhu_2026_LLaDA_1_5_Variance_Reduced_Preference_Optimization_for_Large_Language_Diffusion_M`
- 发表处：arXiv 2505.19223（正文未标会议；目录名标 2026，LLaDA-MoE 的参考文献标 2025）
- 机构：中国人民大学高瓴人工智能学院、蚂蚁集团等
- 类型：方法（偏好对齐）

## 问题

MDM 的对齐工作多把自回归模型的 DPO/RL 框架直接搬来，缺少对 ELBO 似然估计误差的分析，评测也集中在数学和代码。作者要回答：在通用偏好数据上，基于 DPO 的对齐为什么不稳定，以及怎样把方差压下来。

## 方法

DPO 需要精确对数似然，MDM 只能算 ELBO。作者把四个 ELBO 之差组成偏好分数 $s_\theta$，用双重蒙特卡洛估计，并证明损失与梯度的偏差、方差都受 $s_\theta$ 的方差控制（Theorem 1、Theorem 4）。VRPO 用三项不引入偏差的措施降方差：把每个 ELBO 的采样预算加到 $n=8$；把预算全部分给时间步，即 $n_t=n$、$n_{y_t}=1$；让策略模型与参考模型共享同一组时间步和掩码样本（antithetic sampling）。

## 数据与规模

基座是 LLaDA-8B-Instruct（8.02B，32 层，hidden 4096）。训练用 350k 内部偏好对，1 epoch，batch 64，学习率 $5\times10^{-7}$，$\beta=0.2$，另加权重 0.05 的 SFT 损失，序列 packing 到 4096；$n=8$ 时约 405 H100 GPU 小时。数据构成为 35% 创作、18% 知识问答、16% NLP、14% 数学、7% 推荐、5% 代码、3% 推理。评测 9 项，按任务在 diffusion、半自回归、低置信重掩码三种采样中取最好，EOS 置信度置 0；各基准 shot 数与采样步数未报告。

## 主结论

- 相对 LLaDA Instruct 8B，五项主要提升为 GSM8K 78.6→83.3（+4.7）、HumanEval 49.4→52.4（+3.0）、MBPP 41.0→42.8（+1.8）、IFEval 62.2→66.2（+4.0）、Arena-Hard 10.0→14.3（+4.3）；GPQA 33.3→36.9（+3.6），MATH 42.2→42.6（+0.4）（表 1）。
- 朴素 DPO 在多项上回落：GSM8K 80.7、HumanEval 48.2、MBPP 41.4、IFEval 62.0、Arena-Hard 11.9（表 1）。同一批偏好数据下，朴素 DPO 与 VRPO 的结果差异明显。
- 消融中，$n$ 从 1 加到 8，偏好分数估计量方差 44.0→1.0，GSM8K 80.1→83.3；在 $n=4$ 下，$4/1$ 分配对 $1/4$ 分配的方差为 2.2 对 7.3，GSM8K 为 82.8 对 81.4；关掉 antithetic sampling 后方差 2183.7 对 2.2（表 2）。
- 三个随机种子下 GSM8K 82.9±0.6、HumanEval 52.0±0.7（表 5）。开源 Math Step DPO 10K 上，朴素 DPO 77.1（−1.5），VRPO 78.8（+0.2），SFT 78.6（表 6）。

## 作者承认的局限

- 降方差需要更大采样预算，训练开销略有增加。
- 最优分配只针对固定预算在时间步与掩码样本之间的切分，没有研究自适应时间步调度。
- 分析把不稳定主要归因于似然估计方差，承认偏好数据与去噪训练过程的差异也可能起作用。
- 理论上讨论了向 PPO、GRPO 推广，实验只验证了 DPO。

## 可支撑的论点

- MDM 偏好对齐的瓶颈在 ELBO 偏好分数的估计方差；350k 通用偏好对、$n=8$ 就把五项提高 1.8–4.7 分（表 1）。
- 方差下降与下游分数不总是一一对应：关掉 antithetic sampling 后方差从 2.2 升到 2183.7，Arena-Hard 反而 15.6 对 13.9（表 2）。本文认为表 2 适合支持机制判断，不宜当作“方差越低分数越高”的定律。

## 可引用图

- 图 3（`images/3220c27e71723ace48196e2f2bc723b3be6a8645f9c9ea1eb3dc6039c7e6a40d.jpg`）：VRPO 的预算分配与共享采样，左为无优化分配/无 antithetic，右为完整 VRPO，适合讲清三项措施各自作用在何处。
- 图 4（`images/1b586ada429ec1fe85cccb15ffa325e15da274ec1d0cbe5823512f9160d80b20.jpg`、`images/432d762bb4d8b33311076a4e16ab4151afe5e8b5692bfb44fcd6879dadb8a4fa.jpg`）：上下两栏分别对应有/无 antithetic 的训练损失曲线，适合说明方差下降带来的优化稳定性。

## 关联

扩展。它是 LLaDA 的后训练对齐分支，与 d1、GRPO 类扩散 RL 同期但走 DPO 路线；LLaDA-MoE 的 Instruct 版本把 LLaDA-1.5 作为对照基线（平均 45.56）。
