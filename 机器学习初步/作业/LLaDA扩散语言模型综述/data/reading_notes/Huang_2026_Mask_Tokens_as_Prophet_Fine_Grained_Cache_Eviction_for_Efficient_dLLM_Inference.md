# Huang et al. 2026 — Mask Tokens as Prophet: Fine-Grained Cache Eviction for Efficient dLLM Inference

- 目录：`data/mineru/Huang_2026_Mask_Tokens_as_Prophet_Fine_Grained_Cache_Eviction_for_Efficient_dLLM_Inference`
- 发表处：预印本（文中未标注会议或期刊）
- 机构：上海交通大学人工智能学院、华中科技大学、电子科技大学、卡内基梅隆大学
- 类型：系统（推理加速、KV cache 压缩）

## 问题

dLLM 的双向注意力要在每个去噪步缓存整段序列，prefill 阶段就达到峰值显存。自回归模型的 cache eviction 依赖历史注意力累积，忽略了 mask token 的作用；直接搬到 dLLM 会偏向局部邻域，丢掉长程证据。

## 方法

方法训练无关。第一阶段，用初始步所有 mask query 对 prompt key 的注意力求和，得到全局 token 重要性 $I$（Mask-Voting），之后按 $I$ 取 top-$k$。第二阶段先离线按层重要性 $S^{(l)}=1-\cos(h_{\mathrm{in}},h_{\mathrm{out}})$ 分配层预算：边界层多、中间层少，并用 $\beta$ 保底；再在线按每个 head 的 prompt 注意力占比 $P_h$ 分配 head 预算，用 $\alpha$ 保底。prompt KV 每 $T_p$ 步刷新，response KV 每 $T_r$ 步刷新并额外挑 $V$-drift 最大的 $\rho$ 比例。另加 Prompt-State Exclusion 与 Mask-Only Projection 两项工程优化。

## 数据与规模

LLaDA-8B-Instruct 与 Dream-v0-Instruct-7B；LongBench 16 个数据集；8 张 A100 80GB。校准集为 6 类任务各 10 条，共 60 条。默认预算 256，块长 8，prompt/response 刷新间隔 50/5，$\rho=0.25$。方法不训练，因此无训练算力。

## 主结果

- 256 组 KV（不到 5% token）保留 dLLM-Cache 的 94.33%（LLaDA）与 98.66%（Dream），摘要概括为 full-cache 的约 94%（图 3、摘要）。
- 预算 $B=32$ 时，在 LLaDA-8B 上比最强 baseline 高 7.02 分（表 2）。
- 32K prompt：解码快 31 倍，峰值显存低 65%，RTX 4090 上支持 8 倍更长上下文（第 4.2 节）。
- PRe 上加速 10.3 倍（Fast-dLLM 为 7.2 倍）；Qasper 22.71 vs Sparse-dLLM 14.17（表 1）。
- 显存为 full 的 0.8–0.9 倍，而 dLLM-Cache/Fast-dLLM 为 1.2–1.5 倍（表 1）。
- 离线分配约 12 秒/单卡 A100，在线分配与驱逐占推理延迟的 1.3%（第 4.3 节）。

## 作者承认的局限

Limitations 明确写到：目前只研究 dLLM 的 cache eviction；MaskGIT、MAR 等视觉生成框架理论上兼容，但实际效果未知；语言 token 与视觉特征表示差异大，跨域直接套用需要额外的结构分析与适配。

## 可支撑的论点

- mask token 的注意力可以作为任务相关证据的稳定探针：只用初始步打分，就能在 256 组 KV 下保留约 94% 的性能（图 3）。
- dLLM 的层重要性呈双峰、head 功能分化，按层与头分配预算比均匀预算更有效（表 12、图 5）。
- 本文认为，“压缩后偶尔超过 full-cache”（如 Qasper 22.71 vs 16.96）是上下文过滤的副作用，作者在附录 A.3 只给了单例解释，不能当作普遍增益（表 1）。

## 可引用图

- 图 1(a)（`images/330cc17bf1ffe15c9adf868c38914b8bbeb32c612f3a55a0957354f92642761d.jpg`）：mask query 对不同去噪步都集中在少数 prompt token 上，是 Mask-Voting 的经验依据。
- 图 2（`images/b6f935e7bf71f10d99204794fe57bc9b80b48d8fed660b120953feb71802c7d5.jpg`）：Mask-Voting、层/头预算分配到 top-$k$ 驱逐的完整流程。

## 关联

扩展（推理加速）。它直接以 LLaDA 与 Dream 为对象，把主线扩展到长上下文与低显存部署。
