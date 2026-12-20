# Huang et al. 2025 — Diffusion Language Model Inference with Monte Carlo Tree Search

- 目录：`data/mineru/Diffusion_Language_Model_Inference_with_Monte_Carlo_Tree_Search`
- 发表处：未标注
- 机构：AWS AI Labs、Dartmouth College
- 类型：方法（推理时搜索，不改权重）

## 问题

DLM 推理要在每步决定“解掩哪些位置、填什么 token”，是一个组合搜索问题。现有做法用置信度贪心，容易短视：高置信 token 一旦固定，后续只能迁就；另一类方法训练辅助采样器来决定更新顺序，增加复杂度且难迁移。

## 方法

把解码动作写成 $a=(i,v)$。先用置信度调整分数 $s=p(v)\cdot e^{-H}\cdot\sigma(\gamma\Delta)$ 过滤，每个位置留 top-$K_1$ 个 token，再全局留 top-$K_2$ 个动作（式 5–8）。对每个动作做 rollout，奖励取剩余掩码位置熵的下降比例（式 9）。MCTS 只在初始化阶段运行：收集 C 个长度为 $L_c$ 的部分解后停止，选信息增益最高者，其余位置用置信度解码补齐。另加任务分解：用 two-shot 提示让模型先写 3 个子任务，再依次求解。整个过程不训练。

## 数据与规模

LLaDA-8B-Instruct、LLaDA1.5-8B、Dream-7B 三个 7–8B 主干；GSM8K、ARC-C、HumanEval、MMLU、DROP、Countdown；生成长度 256；$L_c$=20、$K_1$=3、$K_2$=5、C=3；2×A100 40G。

## 主结果

- 表 1：LLaDA 的 GSM8K 58.3→66.7（+8.4，14.4%），ARC-C 72.2→82.1（+9.9），HumanEval 40.2→47.5（+7.3，18.2%），DROP 58.2→71.0（+12.8，22.0%）；六项平均 +8.1（18.2%）。
- 表 1：LLaDA1.5 的 GSM8K 62.3→69.0；Dream 的 ARC-C 78.0→88.5（+10.5）。
- 表 2（LLaDA）：去掉 MCTS 后 ARC-C 82.1→81.0、DROP 71.0→64.9；去掉任务分解后 DROP 降到 65.7；去掉置信度分数后 DROP 降到 60.1。
- 表 7：GSM8K 上 LLaDA 为 9.64 s，Best-of-15 为 15 倍，MEDAL 为 12.3 倍，准确率 58.3/65.3/66.7。
- 表 5：接入 ADAS 智能体框架，DROP 73.0、MMLU 46.5，高于 LLaDA+ADAS 的 71.2/41.0 与 Llama+ADAS 的 65.2/45.2。

## 作者承认的局限

只测单模态文本 DLM；实验限于独立推理，接进多步智能体只是初步案例；全流程 MCTS 因分支随词表与长度爆炸而不可行，只能在初始化阶段使用。

## 可支撑的论点

- 不训练、只改解码，也能把 LLaDA 的 DROP 从 58.2 提到 71.0，说明掩码扩散的解码顺序本身是可优化的变量（表 1）。
- 本文认为，表 7 的 12.3 倍运行时间接近 Best-of-15 的 15 倍而准确率更高，可作为“搜索比多次采样更省算力”的证据，但只在 GSM8K 上测过。

## 可引用图

- 图 1（`images/8b565017f4b41c80df117080edff88c01335dac9bbb123d2cce7809941a78ef2.jpg`）：MCTS 初始化与任务分解两个模块，根节点为全掩码序列。
- 图 3（`images/f72b3301cd8684eb09182fcd861af400aed2f285fd6eeaa09ec5c2e7de4979c1.jpg`）：Selection、Expansion、Simulation、Backpropagation 的单步示例。

## 关联

扩展。LLaDA 系列的推理时扩展，不改权重；与 d1 的强化学习路线互补，也直接暴露了“解码顺序”这一自由度。
