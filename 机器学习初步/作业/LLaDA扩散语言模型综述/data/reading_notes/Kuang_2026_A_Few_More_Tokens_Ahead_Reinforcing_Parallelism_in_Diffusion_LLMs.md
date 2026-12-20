# Kuang et al. 2026 — A Few More Tokens Ahead: Reinforcing Parallelism in Diffusion LLMs

- 目录：`data/mineru/Kuang_2026_A_Few_More_Tokens_Ahead_Reinforcing_Parallelism_in_Diffusion_LLMs`
- 发表处：原文未标注（预印本格式）
- 机构：华东师范大学、复旦大学
- 类型：方法（RL 后训练）＋评测

## 问题

并行生成被当作扩散语言模型的固有优势，但常用推理评测每步只提交一到两个 token。作者先做固定配额评测：用统一的 512 token 预算，每步提交置信度最高的 $k$ 个位置。结果到 $k=16$ 时，四个模型在数学与代码上的所有组合都低于 15%。已有的 JustGRPO 用单 token 自回归式 rollout 做 RL，推理时再切回并行解码，准确率仍随每步 token 数迅速下降。作者称这种落差为 Parallelism Gap。

## 方法

先用探针定位边界：取真实前缀，后面接 32 个全掩码 token，一次前向看目标概率、最大置信度与熵随距离怎么变。质量集中在靠近前缀处，数学的有效预测范围比代码长。据此提出 RePara：在共享掩码状态上，一次前向采样连续 $m$ 个 token，块概率取各位置条件概率之积（式 1），整块作为一个动作；块长可固定为 2（Fix2），也可按归一化熵阈值自适应。优势仍来自最终答案对错的分组标准化，但 GRPO 的比率改用块联合概率（式 4–5）。同块 token 共用一个条件状态，rollout 与训练时 log-prob 重算的前向数都从 $N$ 降到 $N/M$。

## 数据与规模

LLaDA-8B-Instruct 与 SDAR-8B-Chat 两种架构。GSM8K 与 MATH（评 MATH-500）；128 次优化步，rollout 长 256，全局 64 个 prompt、每个 16 条 completion；bf16 全参数训练，64×H200，LLaDA/MATH 一次训练约 497 GPU 小时。代码用 AceCode-Hard，另做中等数据与 JustGRPO 初始化两组干预。

## 主结果

- 表 1（$L=512$）：Diff#16 时 RePara 在 GSM8K 为 68.54、MATH-500 为 26.80，JustGRPO 为 28.20 与 12.80，差 +40.34 与 +14.00 个百分点；Diff#1 时 GSM8K 都是 87.95，MATH-500 为 47.80 对 47.00。
- 表 1：Diff#8→#16，RePara 的 GSM8K 掉 12.73 点，JustGRPO 掉 46.86 点，差距体现在保持能力上。
- 表 2（SDAR，$L=512$）：Diff#4 的 GSM8K 81.80 对 46.63，MATH-500 40.40 对 35.40；Diff#2 的 GSM8K 72.63 对 55.12。
- 表 3：Fix2 的核心步时 213.39 s 对 JustGRPO 422.64 s（1.98×），含 checkpoint 与指标准备为 1.96×；自适应版只有 1.14×，因为块数不齐产生同步等待。
- 图 3：数学里目标概率的 80% 保持边界约在 2.9–3.6 个 token，代码为 1.9–2.1；置信度边界数学 3.8–5.7、代码 2.3–3.3。
- 表 12（代码）：Fix2 的 HumanEval 10.98、MBPP 14.60，JustGRPO 为 50.00、47.60，直接迁移明显掉点。

## 作者承认的局限

数学收益只在 GSM8K／MATH-500 与 LLaDA／SDAR 上验证，训练 rollout 256、评测不超过 512，更长推理未测；数学增益不能稳定迁移到代码，换简单数据或从 JustGRPO 初始化也只有条件性改善，且缺少同预算的 JustGRPO 续训对照；方法缩小了 Parallelism Gap，但 Diff#8 到 #16 仍下降；前缀探针只描述边缘预测，不能证明整块联合正确。

## 可支撑的论点

- “能并行预测”不等于“能可靠并行提交”：固定配额下 16 token/步时全部模型—任务组合低于 15%（图 2），这直接限制了“扩散天然适合并行”的说法。
- 用短连续块作为 RL 动作单元，可显著抬高并行解码下的数学准确率（表 1、表 2），代价是训练块不能随意加长（表 8），代码上直接迁移还会大幅掉点（表 12）。
- 本文认为，1.96× 的加速来自前向数减半，而不是模型变小；自适应块长因批内同步尾部只快 14%，引用加速比时要区分两种设置。

## 可引用图

- 图 2（`images/e5c67acdd01847f1bdb294e2a91f80f1c89e60a2a3936168d79cdc0533e36098.jpg`）：四个模型在 1／2／4／8／16 TPD 下的完整曲线，是 Parallelism Gap 的主证据。
- 图 3（`images/a89b0ba094f2a87a5c59f447c75c1841edd502e98cdd90bdb4a8aea77ae084b1.jpg`）：目标概率、置信度、熵随块内距离衰减，数学与代码的保持边界不同。
- 图 6（`images/03d31a67314a718f555dbd0aba5c7e4de993eac82830c5edfdd1244b4ad9dfc6.jpg`）：JustGRPO 单 token rollout 与 RePara 块 rollout 的对照，画出前向数如何从 $N$ 降到 $N/M$。

## 关联

批评兼扩展。前半部分用统一配额拆掉“并行即优势”的默认前提，后半部分给出针对性的 RL 修补，是对主线能力边界的一次压力测试。
