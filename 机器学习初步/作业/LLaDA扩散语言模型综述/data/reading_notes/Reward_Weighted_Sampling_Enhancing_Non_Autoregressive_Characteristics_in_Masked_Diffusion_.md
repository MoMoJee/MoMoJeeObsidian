# Gwak et al. 2025 — Reward-Weighted Sampling: Enhancing Non-Autoregressive Characteristics in Masked Diffusion LLMs

- 目录：`data/mineru/Reward_Weighted_Sampling_Enhancing_Non_Autoregressive_Characteristics_in_Masked_Diffusion_`
- 发表处：未报告（预印本格式）
- 机构：KAIST AI、成均馆大学
- 类型：方法（推理期解码）

## 问题

掩码扩散的标准解码按每个位置的置信度选 top-k 解锁。作者观察到，已解锁 token 的近邻会因上下文邻近而置信度偏高，结果解锁顺序近似自左向右，退回自回归模式，双向上下文没有被利用。已有的重掩码研究没有直接从全局序列质量入手改变解锁顺序。

## 方法

每步先用 argmax 把掩码位置补成完整候选句，交给外部奖励模型打分，再用 Nectar 验证集统计量归一化。把归一化奖励经 sigmoid 与开方映射成缩放因子，乘以全部 logits（$L'=L\cdot s_R\sqrt{\sigma(r)+\epsilon}$），再按缩放后的 softmax 置信度选 top-k 解锁。由于对同一位置的所有 token 同乘一个正数，argmax 不变，只有位置之间的排序会变。理论上给出秩反转的充分条件（总间隔 $\Sigma$ 或最小间隔 $\delta$），并证明奖励加权后期望奖励单调不减。

## 数据与规模

基座为 LLaDA-8B-Instruct，128 步去噪、块长 32、最长 256 token。奖励模型 6 个（3B–8B，来自 RewardBench）。评测用 RewardBench、MT-Bench、自建 100 条关键词约束集与 HumanEval。硬件 A100 40GB，不做训练。

## 主结果

- RewardBench 上 6 个奖励模型的胜率 55.8%–60.9%，GOD 从默认的 1.426 升到 2.394–2.658（表 1）。
- MT-Bench 多轮对话，GPT-4.1 评判、两种顺序取平均，胜率 60.0%–65.0%（表 2）。
- 关键词约束任务：覆盖都在 3.6–3.7/4，困惑度下降 12%–16%，GOD 平均翻倍以上（图 6）。
- HumanEval Pass@1 从 17.68% 升到 19.51%–24.39%，最好为 +6.71 个百分点（表 4）。
- 按 GOD 分五档，6 个奖励模型中有 5 个的胜率随非自回归程度单调上升（表 5）。

## 作者承认的局限

推理时间增加约 21%–33%；效果依赖外部奖励模型的质量，若奖励模型有偏或与人类偏好不一致，可靠性会下降。

## 可支撑的论点

- 掩码扩散的“非自回归”是采样策略的属性，不是架构自动带来的：只改解锁顺序，GOD 翻倍，HumanEval 最高提升 6.71 点（表 1、表 4）。
- 本文认为，奖励模型既用于引导又用于评测（在 RewardBench 上对比默认采样），存在一定循环性；HumanEval 只报 Pass@1 且未说明采样次数与置信区间，+6.71 应视为上限估计。

## 可引用图

- 图 1（`images/c4ebdc2db4f78ad178f2e55ba728c0fdb2d0ce6e229d237a39f9899ce12e3b36.jpg` 等 3 张：`3a19c2b312b928f18308ec16221222343efa6951ffa64ee270a9f8ff8dbae6bb`、`c521448efbef3d5a5a4dd48dbcb837a681fcb8979d84ab69bc5d199586133552`）：自回归、置信度采样、RWS 三种解锁顺序，能直观说明对角线式偏差。
- 图 3（`images/ef8b42ad84b2429ccb94a204b4cbb7424c38b04ba3fcce5d041c3d29e1c73890.jpg`）：每步“预测—打分—缩放—选择”的流程，说明全局信号如何进入局部选择。

## 关联

扩展。把 LLaDA 当作现成基座，在推理阶段改造解码，与重掩码、并行解码类工作同期。
