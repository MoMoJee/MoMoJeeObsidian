# Liu et al. 2026 — dLLM-Cache: Accelerating Diffusion Large Language Models with Adaptive Caching

- 目录：`data/mineru/dLLM_Cache_Accelerating_Diffusion_Large_Language_Models_with_Adaptive_Caching`
- 发表处：arXiv 2506.06295（v3, 2026）
- 机构：未在解析文本中标注
- 类型：方法 / 系统（免训练缓存加速）

## 问题

dLLM 的双向注意力使标准 KV cache 失效，生成长度 N 需要 N 次去噪、每次重算全序列注意力，复杂度 O(N³)。现有缓存方法要么需要缓存感知训练，要么对所有层、所有 token 用统一策略；但 prompt 几乎不变，response 只有少数 token 在相邻步显著变化。

## 方法

分两套缓存。Prompt cache 每隔 K_p 步才重算一次，其余步直接复用；response cache 每隔 K_r 步全量刷新，中间步只更新一部分 token。选哪些 token 由 V-verify 决定：算当前 V 与缓存 V 的余弦相似度（式 7），取相似度最低的 ⌊ρ|y|⌋ 个 token 重算 K、AttnOut、FFNOut，V 则整体覆盖。作者先用图 1、图 2 证明 V 的变化与 AttnOut/FFNOut 变化高度相关，所以用 V 当代理指标。默认 ρ=0.25。

## 数据与规模

LLaDA 8B 与 Dream 7B，各含 Base 与 Instruct；8 个 benchmark（GSM8K、GPQA、Math、MMLU、MMLU-pro、BBH、HumanEval、LongBench）。单张 RTX 4090 测 TPS 与 FLOPs；缓存为每层 K/V/AttnOut/FFNOut 各一份，显存约 T×d×4×L。

## 主结果

- LLaDA Instruct，GSM8K（表 1）：TPS 6.95→29.75（4.28×），FLOPs 16.97T→2.92T（5.81×），分数 77.48→78.54。
- LLaDA Instruct，GPQA：FLOPs 22.07T→2.73T（8.08×），分数 29.01 不变。
- LongBench-HotpotQA（附录 A.1）：FLOPs 降 9.1×，F1 34.56→36.10；LongBench 平均分 39.14→38.61（表 6）。
- Dream Base，GPQA（表 5）：5.33×，快于 Fast-dLLM 的 3.83× 与 dKV-Cache 的 1.74×，分数 34.15 为三者最高。
- 显存（表 3）：LLaDA Base 16.94→17.93 GB，增加不到 1 GB。

## 作者承认的局限

长序列下缓存中间特征会增加显存，缺少 PagedAttention 一类管理；这是近似方法，用少量精度换速度，不是无损 KV cache。

## 可支撑的论点

- dLLM 的重复计算主要来自“静态 prompt + 稀疏变化的 response”，把两者分开缓存，可在准确率不降的情况下拿到 4–9× 的 FLOPs 缩减（表 1、表 5）。
- 本文认为，V-verify 的有效性依赖“V 变化能预测下游特征变化”这一经验相关性（图 2），原文没有给出误差上界；因此它更适合作为工程加速证据，不宜写成 dLLM 可无损缓存的证明。

## 可引用图

- 图 1（`images/0826d5f2aeb25d538662da2b899db1ad6f85b5bf4bea82043475895cc7f9b53c.jpg`）：相邻去噪步 K/V/AttnOut/FFNOut 的余弦相似度热图，直接展示 prompt 稳定、response 稀疏变化。
- 图 3（`images/83e83e5497f78cac6974b7522ea298b183c2dbd2037748234dc146fcfd67f868.jpg`）：长短间隔缓存与 V-verify 部分更新的流程，适合放进加速章节。

## 关联

扩展。它直接以 LLaDA 8B 为主实验对象，在 Fast-dLLM 的 KV 复用之外把 FFN 也纳入缓存，是 LLaDA 推理加速链条上的一环。
