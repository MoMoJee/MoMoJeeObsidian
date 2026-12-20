# Long et al. 2026 — Focus-dLLM: Accelerating Long-Context Diffusion LLM Inference via Confidence-Guided Context Focusing

- 目录：`data/mineru/Focus_dLLM_Accelerating_Long_Context_Diffusion_LLM_Inference_via_Confidence_Guided_Context`
- 发表处：预印本（原文未标注会议）
- 机构：北京航空航天大学、香港科技大学、商汤研究院
- 类型：方法/系统（免训练的长上下文推理加速）

## 问题

扩散大模型每步做双向全注意力，上下文一长，计算量按平方增长。近似 KV cache 只减少状态刷新，注意力仍覆盖全部历史；稀疏注意力要用“当前待解码 token”作 query 估重要性，但扩散解码时哪些位置会解掩码事先未知，已有工作只能用粗粒度代理，剪枝不准。

## 方法

先利用观察：同一位置的置信度在相邻两步强相关，用上一步置信度 top-4 预测本步解掩码位置，平均召回 96.1%（图 1）。据此在仍掩码的位置里按上一步置信度选 top-$k$（$k=\rho n^{(t)}$）作为 focus 集，再向左右扩成宽度 $w$ 的窗口，只有这些位置算 query。注意力侧做 sink-aware 剪枝：前 $l_{\text{dense}}$ 层保持稠密，用切层处注意力挑出 top-$N_{\text{sink}}$ 个 attention sink，并在更深层复用其位置；prompt 按块求代表 key，用 focus query 与块的相关性选 top-$C$ 块，最终只对“sink ∪ 选中块 ∪ 全部 response”做注意力（式 8、9）。全流程免训练，块入口仍做一次完整 KV 刷新。

## 数据与规模

模型为 UltraLLaDA 与 Dream-7B-Instruct，benchmark 为 LongBench，另做 32K 的 Niah 检索。硬件 H200。超参 $\rho=4$、$w=8$、$l_{\text{dense}}=6$、$\alpha=0.5$、sink 数 $0.01M$、块大小 64；Dream 末尾四层额外稠密。未训练，数据与算力未报告。

## 主结果

- LongBench 平均分（UltraLLaDA）：Vanilla 44.90、Fast-dLLM 44.74、Sparse-dLLM 44.86、SparseD 44.70、Focus-dLLM 45.14。表 1。
- Dream-7B-Instruct：Focus 42.82、Vanilla 43.03、SparseD 43.59、Fast-dLLM 42.75。表 1。
- 加速比随上下文增长：8K 时 9.4×，32K 时 29.6×；32K 相对 Fast-dLLM 为 2.05×。图 5。
- 消融（UltraLLaDA，16K）：Fast-dLLM 44.74 / 11.03 tokens/s，只加稀疏注意力 44.84 / 17.68，合用 45.14 / 17.71。表 2。
- 去掉 attention sink，Dream 平均分从 42.82 掉到 41.47，HotpotQA 从 38.96 掉到 37.17。表 3。

## 作者承认的局限

Limitations 两条：只在文本任务验证，扩展到多模态推理是未来方向；超参人工设定，未必在所有专门领域最优，希望做成自适应调节。

## 可支撑的论点

- 扩散解码的“下一步解哪里”可由上一步置信度预测，召回 96.1%，这为扩散模型上的稀疏注意力提供了可靠 query 来源（图 1、表 2）。
- 长上下文扩散的加速收益随长度放大，8K 到 32K 从 9.4× 升到 29.6×，说明瓶颈确在全注意力（图 5）。
- 本文认为，表 1 中 UltraLLaDA 平均领先仅 0.24–0.44，且 Qasper 从 19.14 掉到 17.02；引用时宜写“平均持平略升、单项有掉点”。

## 可引用图

- 图 1（`images/82aa03b578b37cee0787c075526ed73dd26a3e187ab8f48b7a26298048be771c.jpg`、`images/d581aab940c94a64bcefa136cf4a757e0aceb0d0743dd4004cec1e2180792ba6.jpg`）：置信度跨步相关性与 top-4 预测的逐步召回。
- 图 2（`images/8026e080557ff27d82bcb9db57d13ab8e74253c8e1939e6789b89bcd94661c60.jpg`）：注意力局部性与跨层一致的 sink 竖带。
- 图 3（`images/ab7344f7b6348cb320c7a30d3512b4403d2660af706ff1663c0189880b65dbf3.jpg`）：从预测解掩码位置到检索相关块的整体流程。

## 关联

扩展。接在 UltraLLaDA、Dream 之上做推理改造，与 Fast-dLLM、Sparse-dLLM、dKV-Cache 同属一条加速线；本文认为它把并行解码加双向注意力的系统代价具体化了。
