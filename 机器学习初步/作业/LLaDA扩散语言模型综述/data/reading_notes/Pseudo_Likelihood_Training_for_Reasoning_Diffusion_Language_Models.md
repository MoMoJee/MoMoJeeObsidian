# Shankar — PADRE: Pseudo-Likelihood Training for Reasoning Diffusion Language Models

- 目录：`data/mineru/Pseudo_Likelihood_Training_for_Reasoning_Diffusion_Language_Models`
- 发表处：未报告（预印本格式）
- 机构：马萨诸塞大学阿默斯特分校
- 类型：方法

## 问题

策略梯度强化学习需要序列似然，自回归可逐 token 分解，掩码扩散的联合似然不可解。已有做法要么用 ELBO 的蒙特卡洛估计，方差大且难扩展；要么像 d1 用单步平均场近似条件概率，作者指出梯度有偏。

## 方法

从 KL 正则 RL 与 Boltzmann 目标 $q\propto\pi_{\text{ref}}\exp(r/\beta)$ 的等价性出发，改去匹配 $\pi_\theta$ 与 $q$ 的单 token 条件分布：由 Hammersley–Clifford 分解，条件分布全同则联合分布相同。构造按 $\pi_\theta(y^{-i})$ 加权的条件 KL 目标 $J_{\mathrm{PKL}}$（式 10），可用 $\pi_\theta$ 的样本在线估计，最优解与策略梯度一致；条件似然用“只遮第 i 位、读一次去噪器”近似（式 16）。为减少前向，提出 PKL-U（子集 U 的块平均场）与 PKL-T（按解锁顺序限注意力），并以 0.15 概率遮挡提示 token。更新沿用 GRPO 的组归一化与裁剪。

## 数据与规模

在 LLaDA-8B 上微调，8 张 A100-80G，学习率 5e-6，训练 1 万步。评测 GSM8K、MATH、MATH500、HumanEval、MBPP（0-shot）；训练 token 与 GPU 时数未报告。

## 主结果

- GSM8K 87.3、MATH500 42.4、MATH 44.3（PKL⁺）；d1-LLaDA 为 82.1 与 40.2，LLaDA-8B 为 78.3、36.2、38.9（表 1）。
- 似然近似质量：d1 的单步近似与真实 KL 相差 2.87（GSM8K）与 3.15（MATH500），PKL 的平均条件 KL 在 1 左右（图 2）。
- 代码：HumanEval 512 token 下 38.6，d1 为 37.8；MBPP 512 下 45.4，d1 为 42.8（表 2）。算力对齐后低预算时 d1 更好，预算增大后 PKL 反超（图 4）。

## 作者承认的局限

快速近似仍带有与 Nie et al.、Zhao et al. 相同的理论问题，缺少可扩展性保证；实验数据集有限；数独这类长链推理任务上扩散模型本就较弱，条件近似可能更差。

## 可支撑的论点

- 扩散模型的 RL 后训练不必依赖精确联合似然：条件伪似然目标与策略梯度同最优解，只需单次前向读出条件概率（式 10、定理 1、式 16）。
- 本文认为，表 1 基线数字全部引自文献，未在同一管线复跑；PKL 85.6 到 PKL⁺ 87.3 的差来自提示遮挡扰动，说明部分增益来自正则化；PKL-U 的 MATH 43.2 高于 PKL 的 41.6，与正文表述有出入。

## 可引用图

- 图 1（`images/5d3327f4681912f9c77845ac1437cb183d9f206fbb12304528de3b9e1902615d.jpg`）：在生成序列后拼接掩码行、共享位置嵌入以读条件概率，说明 dLLM 似然估计的关键技巧；图 2（`images/c3e1a635e4aaa81cf6437711b8338b8c437936b21489251ae3b30c47856649b5.jpg`）给出各变体的 KL 对比。

## 关联

扩展。接在 LLaDA 与 d1 之后，处理扩散模型的 RL 推理微调，与 VRPO、wd1 同期竞争。
