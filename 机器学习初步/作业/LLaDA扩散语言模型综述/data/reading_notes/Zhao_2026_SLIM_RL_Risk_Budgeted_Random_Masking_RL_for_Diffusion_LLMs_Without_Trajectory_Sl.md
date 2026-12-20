# Zhao et al. 2026 — SLIM-RL: Risk-Budgeted Random-Masking RL for Diffusion LLMs Without Trajectory Slicing

- 目录：`data/mineru/Zhao_2026_SLIM_RL_Risk_Budgeted_Random_Masking_RL_for_Diffusion_LLMs_Without_Trajectory_Sl`
- 发表处：arXiv 预印本（正文未标注会议）
- 机构：丹麦技术大学、MBZUAI、Iowa State University、Red Hat AI / MIT–IBM Watson
- 类型：方法（dLLM 强化学习）

## 问题

dLLM 的 RL 已转向轨迹感知：当前最优的 TraceRL 认为随机掩码与推理轨迹不匹配，把一条 rollout 切成最多 $\lceil K/s\rceil$ 个轨迹对齐样本，成本随块大小 $K$ 增长。作者要回答的是：不重建轨迹能否打平。他们指出两个独立弱点：rollout 用点式置信度阈值，容易在一步内提交过多“刚过线”的 token；优化端随机掩码的梯度方差高。

## 方法

第一件是 $\tau$-budget 解码器：候选集仍是 $p_i>\tau$ 的位置，但按不确定度 $u_i=1-p_i$ 升序累加，只提交累计值不超过预算 $B_s=m(1-\tau)$ 的最长前缀（式 4–5）。它免训练，可同时用于 rollout 与推理。第二件是免轨迹目标：序列级几何平均重要性比（式 7）替代 token 级比，对掩码水平用 $Q=3$ 点 Gauss–Legendre 求积去掉随机 $t$ 的方差，优势用未归一化的 $r_j-\bar r$（式 8–9）。第三件是保均值、逐块单调递减的掩码表 $p_1\ge\cdots\ge p_B$：块因果下最早块条件最强，就给它最高掩码率，把梯度集中到后续 token 依赖的位置。

## 数据与规模

基座 SDAR-4B-Chat（块大小 16 与 4）、SDAR-1.7B-Chat（块 4）。数学用 MATH（level 3–5），代码用 PrimeIntellect-verified；4B 在块 16 训 160 步、块 4 训 100 步，代码模型从 4B 数学模型续训。每步 128 条 prompt、$G=8$、温度 1.0，学习率 $1\times10^{-6}$，$\epsilon=0.1$，KL 系数 0.01，8 张 A100 40GB。

## 主结果

- 表 1，块 16：$\tau$ 解码下 MATH500 32.91 vs TraceRL 26.09、GSM8K 75.03 vs 64.19；动态采样下 31.36 vs 25.04、71.04 vs 59.99。随机掩码 RL 几乎没离开基座（12.82 / 47.71）。
- 表 3：块 16 时对 TraceRL 的优势为 +6.32（MATH500）与 +11.05（GSM8K）；块 4 缩小到 +0.33 与 +0.23。
- 表 1：块 4 时 4B 模型 MATH500 47.09，高于 LLaDA-8B 的 36.33（动态）与 Dream-7B 的 33.40，仍低于 Qwen2.5-7B 的 49.67。
- 代码 RL：MBPP 比 TraceRL 高 4.20、HumanEval 高 3.65；TraceRL 在块 16 上代码反而退化（MBPP 35.96、HumanEval 44.65）。
- 训练成本（表 6、图 2）：块 16 时只需 TraceRL 最佳精度所用数据的 0.46×；1.7B 块 4 为 0.76×。
- 表 2 消融：$Q=2$ 降到 26.56，rollout 换回动态采样降到 27.09，token 级比降到 28.09，均匀掩码降到 27.00。
- 表 5：块 4 的 TPF 1.94 vs TraceRL 1.72（MATH500，动态采样）。

## 作者承认的局限

未单列 Limitations。结论把“更大块、更长回复下精确轨迹重建是否仍值得”留给未来工作；正文也说明 $\tau$-budget 的“错误提交预算”依赖“最大置信度近似正确概率”这一假设，只近似成立。

## 可支撑的论点

- 轨迹切片不是 dLLM RL 的必要条件：控制 rollout 提交风险并把掩码目标方差降下来，随机掩码可以在块 16 上超过轨迹对齐方法（表 1、表 3）。
- 块越大，轨迹对齐的切片成本越高、收益越不稳；块 4 时两种方法基本打平（表 3）。
- 本文认为“0.46× 数据”是达到同一精度所需的累计样本，不等于总算力减半；且全部结果来自 SDAR 一个家族，外推到全注意力 DLM 需谨慎。

## 可引用图

- 图 1（`images/7b953d45348fdc5f221aa7711dabbedbfcfbc0dae6910b7da653f595c6e971a0.jpg`）：同一步、同一候选集下动态采样与 $\tau$-budget 的差别，一张图讲清“点式阈值 vs 累计预算”。
- 图 2（`images/b5b13c3f5c5a00aa0f66ebb33631a32f52463456721acdbe62808a6eb8c5d43e.jpg`）：MATH500 精度对累计训练样本，随机掩码、TraceRL、SLIM-RL 三条曲线的交叉位置。

## 关联

扩展。它接在 d1、TraceRL、SDAR 之后，是“RL 后训练”这一支里对轨迹重建必要性的直接反驳；与 DOS、Revise 同属推理/训练顺序之争。
