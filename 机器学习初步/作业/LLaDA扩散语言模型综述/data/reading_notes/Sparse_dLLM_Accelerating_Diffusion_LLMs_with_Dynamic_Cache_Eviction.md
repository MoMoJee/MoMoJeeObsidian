# Song et al. 2025 — Sparse-dLLM: Accelerating Diffusion LLMs with Dynamic Cache Eviction

- 目录：`data/mineru/Sparse_dLLM_Accelerating_Diffusion_LLMs_with_Dynamic_Cache_Eviction`
- 发表处：会议论文（AAAI 排版；扩展版 arXiv:2508.02558）
- 机构：复旦大学计算机学院、上海创智学院、上海 AI Lab
- 类型：系统（免训练推理加速）

## 问题

dLLM 每步都要重算整条序列（含 prompt、已生成 token 与掩码）的 QKV，复杂度 $O(L^2)$，吞吐明显低于同规模 AR 模型。已有的 dLLM-Cache、dKV-Cache、Fast-dLLM 都靠"连续步 KV 近似不变"来复用，但存全层全序列状态，长上下文显存撑不住。作者要先弄清 dLLM 注意力到底能不能稀疏化。

## 方法

用 LLaDA-8B-Instruct（$L=66$、$T=32$、block 32）画注意力图，得到两条观察：层内稀疏且形状稳定（局部对角 + 少数竖直的"关键 token"），关键 token 的显著性跨解码步几乎不变，且 dLLM 没有 AR 那种对首 token 的异常聚焦。据此做动态双向驱逐：只缓存当前解码块之外的 KV，把前缀与后缀拼成候选集（式 1），用当前块的 $Q$ 与候选 $K$ 算分数，经 kernel 为 3 的 max-pool 后取 top-$k$，$k=(L-b)\cdot r$；保留比 $r=0.5$。另外把缓存更新延迟一步：图 4 显示第 0→1 步 KV 的 L2 变化最大，等到第 1 步再写缓存更稳。换块时整体清空重建。

## 数据与规模

模型：LLaDA-8B-Instruct、LLaDA-1.5、Dream-v0-7B-Base/Instruct。设置：block 32、$r=0.5$、$s=3$、随机种子 2025，沿用官方解掩策略；单张 RTX 4090（48GB）。评测：MMLU 5-shot、ARC-C 0-shot、PIQA 0-shot、GPQA 5-shot、GSM8K 4-shot、MATH 4-shot、HumanEval 0-shot，另加 LongBench。

## 主结果

- LLaDA-8B-Instruct（表 1）：GSM8K 吞吐 4.57→26.45 TPS（5.8×），MMLU 9.48→31.89（3.4×）；七项平均准确率 59.24→59.86；峰值显存 15.54→15.73 GB（差不到 0.5 GB）。
- Dream-v0-7B-Instruct（表 2）：GPQA 6.29→32.63 TPS（5.2×）；HumanEval 57.93→50.00，是全部配置里唯一明显掉点的任务。
- 长上下文（图 5）：4k 长度时吞吐约为 vanilla 的 10×；Fast-dLLM 在同长度出现 OOM。
- LongBench（表 3）：LLaDA-8B-Instruct 34.55→34.46，Dream-v0-7B-Instruct 38.62→38.30。
- 消融：延迟 1 步在 ARC-C 上 88.47、36.85 TPS；延迟 3 步准确率 89.49 但吞吐降到 35.38（表 4）。双向稀疏优于只稀疏前缀（表 5，MATH 34.42 对 34.18）。

## 作者承认的局限

原文未单列 Limitations 小节。正文承认 Dream 的 HumanEval 掉点来自通用驱逐策略删掉了语法关键 token（变量类型、数字字面量），并说明这是策略的副作用而非随机波动。

## 可支撑的论点

- dLLM 推理的主要开销是每步全序列重算，而不是参数规模；免训练的 KV 驱逐与稀疏注意力能在准确率基本不变时拿到 3–6 倍吞吐（表 1、表 2）。
- "关键 token 显著性跨步稳定"是这类方法的前提，作者用 LLaDA 的逐层注意力图直接验证（图 2）。
- 本文认为，代码类任务上的掉点说明该前提在需要精确语法的场景并不总成立；10× 是 4k 上下文与特定 block/保留比下的结果，不宜当作通用加速比。

## 可引用图

- 图 2 的中间层两幅（`images/8062ea1ad3002ebe1af484a7b1ab33745aadde6d73a0099d4cd47d5f8d458382.jpg`、`images/4e418a54f5d5d4d7888f9353c8ad78f143bb370259001bf8288fec0edb3828a1.jpg`）：同一层在第 0 步与第 15 步的注意力图，竖直亮带位置几乎不动，是"显著性稳定"的直接证据。
- 图 3（`images/666fa304c839ebc7f28c06ac53b678e9ce7bd2f5dcc59147ee4369e1f5fe0a03.jpg`）：整体框架，标出延迟缓存、双向候选集与 top-k 驱逐的位置。
- 图 4（`images/fef763f0b44019c796c60241b9bb3c1a9ad4e3e539400a954eb908c41850b6e1.jpg`）：块外 KV 在相邻步之间的 L2 变化，第 0→1 步的尖峰支撑"延迟一步"的设计。

## 关联

扩展。它把 LLaDA/Dream 的推理成本问题具体化，并给出可直接插到现有权重上的加速方案；与 Fast-dLLM、dKV-Cache 属同一竞争线，比较时要注意显存口径。
