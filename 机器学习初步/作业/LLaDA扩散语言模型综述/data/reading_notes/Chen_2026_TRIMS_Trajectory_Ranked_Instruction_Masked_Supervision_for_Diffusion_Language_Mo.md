# Chen et al. 2026 — TRIMS: Trajectory-Ranked Instruction Masked Supervision for Diffusion Language Models

- 目录：`data/mineru/Chen_2026_TRIMS_Trajectory_Ranked_Instruction_Masked_Supervision_for_Diffusion_Language_Mo`
- 发表处：arXiv 预印本（PDF 未标注会议）
- 机构：UIUC、Independent Researcher
- 类型：方法（轨迹感知的监督微调）

## 问题

掩码扩散的并行解码收益取决于 token 揭示顺序，但标准训练对每个 token 均匀掩码，从不告诉模型哪些词该先定，训练与推理因此不匹配：推理会退回逐 token 预测或跳过难词。已有轨迹训练多靠扩散模型自身采样蒸馏，成本高。

## 方法

用自回归教师 Qwen3-8B 做一次 teacher forcing，取 completion 每 token 的负对数似然作难度分，按分位数切成 $K$ 个等质量桶，越难桶号越小。训练随机取阈值 $k$：桶号不大于 $k$ 的 token 视为已揭示上下文，以 $0.05$ 掩码；其余以 $0.95$ 掩码，模拟难词先解。该掩码只用于 10% 数据，其余走标准 MDLM，ELBO 不变。

## 数据与规模

训练集为 s1k 的 1K 条 prompt–response，教师 Qwen3-8B，学生 LLaDA-Instruct 与 Dream-Instruct。序列 1024，30 个 epoch，batch 32、梯度累积 4，学习率 $1\times10^{-4}$，LoRA $r=32$、$\alpha=32$，8×A100-80G，训练约 3 小时。评测 GSM8K、MATH、MBPP、HumanEval；TPS 按 Fast-dLLM 置信度采样。

## 主结果

- LLaDA：GSM8K 74.9 / 6.26 TPS，基座 72.6 / 1.00；MATH 34.3 / 4.72，基座 32.2 / 1.00；MBPP 41.8 / 2.81，基座 41.7 / 1.00；HumanEval 37.2 / 3.98，基座 38.3 / 1.00。表 1。
- Dream：MBPP 56.6 / 6.31，基座 57.2 / 1.00；MATH 42.6 / 2.54，基座 39.6 / 1.00；GSM8K 80.3 / 4.11，基座 83.9 / 1.00；HumanEval 57.3 / 2.21，基座 55.2 / 1.00。表 2。
- 多数基准上 d3LLM 的 TPS 更高，但 d3LLM 需 287 GPU 小时筛选、93K 训练样本；TRIMS 为 0.6 GPU 小时、1K 样本。表 3。
- 桶数 $K=8$ 最好；难到易排序整体优于易到难与随机。第 4.3 节、图 6。
- 三种 TRIMS 变体解码中的 token NLL 除最初几步外都低于原模型。图 7。

## 作者承认的局限

未单列 Limitations。作者把与 d3LLM 的 TPS 差距归因于资源取舍，而非能力差异；编码任务并行收益较小，因为代码语法使 token 更可预测。

## 可支撑的论点

- 只用 10% 数据改掩码顺序，LLaDA 的 TPS 从 1.00 提到 6.26，GSM8K 从 72.6 升到 74.9（表 1）。本文认为，揭示顺序是独立于参数量的效率杠杆。
- 本文认为，收益主要来自“难 token 先定锚”而不是更多数据；1K 对 93K 的对比支持数据效率，但两者训练目标与教师信号不同，不能直接读成数据效率的通用结论。

## 可引用图

- 图 2（`images/6d801c22fd38518bd989322244fe4b090cd7d81881717e62af77dba8decc8ae8.jpg`）：方法三段流水线。
- 图 1（`images/12c89553dfb0638b5047a8d35e0d821bb2e5f71309c020a2adaea4b16d183ba4.jpg`）：两模型上的准确率–并行度权衡。

## 关联

扩展。它不改进 LLaDA 的预训练目标，而是用外部 AR 教师的难度信号重排掩码顺序，属于“用后训练换并行解码效率”的分支。
