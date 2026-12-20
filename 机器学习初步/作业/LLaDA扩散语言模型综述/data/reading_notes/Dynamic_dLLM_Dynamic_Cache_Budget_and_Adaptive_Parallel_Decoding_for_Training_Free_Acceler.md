# Wu et al. 2026 — Dynamic-dLLM: Dynamic Cache-Budget and Adaptive Parallel Decoding for Training-Free Acceleration of Diffusion LLM

- 目录：`data/mineru/Dynamic_dLLM_Dynamic_Cache_Budget_and_Adaptive_Parallel_Decoding_for_Training_Free_Acceler`
- 发表处：arXiv 预印本（未标注会议）
- 机构：哈尔滨工业大学（深圳）、华为、Shenzhen Loop Area Institute
- 类型：方法（免训练推理加速）

## 问题

dLLM 每步都要对全序列做双向注意力，复杂度 O(L³)，又不能直接用 KV cache。已有加速要么统一缓存比例，要么固定置信度阈值；但不同层的 token 更新需求从浅到深递增，不同步的置信度分布也在变，静态策略会误判。

## 方法

DCU：用相邻步的层输入余弦距离衡量每个 token 的变化（式 4），按层平均得到 s（式 5），再按 s 的比例把总预算 B_layer×LayerNum 分给各层（式 6）。为避免 token 因连续未被选中而“卡住”，在上一关键 token 周围开固定宽度 B_window 的强制更新窗（式 7）。APD：用次高概率定义置信集中度 c（式 8），用相邻步预测分布的余弦距离定义不稳定度 H（式 10），每步把阈值更新为 τ−αc+βH（式 11）：越集中越早解码，越不稳定越保守。

## 数据与规模

LLaDA-8B-Instruct、LLaDA-1.5、Dream-v0-7B-Instruct；MMLU 5-shot、ARC-C 0-shot、GSM8K 4-shot、GPQA 5-shot、HumanEval 0-shot；默认 B_layer=B_window=32，α=0.001、β=0.0008；NVIDIA Pro6000，另在 RTX 4090 上测低资源。

## 主结果

- LLaDA-8B-Instruct（表 1，生成长度 256）：仅特征缓存平均 2.63×；加并行解码后平均 3.21×。GSM8K 37.29 TPS 对 8.32（4.48×），准确率 78.01 对 78.21；平均准确率 59.33 对 59.67。
- LLaDA-1.5（表 2）：GSM8K 37.02 对 8.30 TPS（4.46×），81.03 对 81.62；平均 3.20×，60.67 对 61.08。
- Dream-v0-7B-Instruct（表 3）：GSM8K 31.48 对 8.05 TPS（3.91×），77.52 对 77.47；平均 2.95×，65.01 对 66.27。
- RTX 4090（表 9）：GSM8K 5.48→29.77 TPS，77.91 对 78.34；HumanEval 9.74→35.19 TPS，37.15 对 37.47。

## 作者承认的局限

只在单模态文本上验证，多模态理解与复杂推理未探索；机制如何推广到视觉、音频或结构化知识尚不清楚。

## 可支撑的论点

- 层间与步间的 token 动态并不一致，按层分配缓存预算比统一比例更有效；准确率几乎不变时，LLaDA-8B 可拿到 3.21× 的平均吞吐提升（表 1）。
- 本文认为，DCU 与 APD 的增益有重叠：表 1 中“仅缓存”已到 2.63×，并行解码只再增加约 0.6×，写成“两项技术各自大幅加速”会夸大；原文没有两者的完整交叉消融。

## 可引用图

- 图 3（`images/3e35ff329f6e74e5ecf57b864c257f85a2417ff7505076fb417481f0bba0e6fd.jpg`）：DCU 与 APD 的整体流程，适合放在“动态调度”一节。
- 图 2(a)（`images/b2923b20a9b69cc5be224139c157515dcc3c15fb09bfb587934c269bba2a5b88.jpg`）：层输入相似度热图；图 2(e)（`images/eae725b44c419d5d3d4ae8ce49174fd8923d72e796d50ce943a277d07a3682c2.jpg`）固定阈值把正确答案挡在门外，是 APD 动机的关键证据。

## 关联

扩展。它在 dLLM-Cache 的 token 级缓存与 Fast-dLLM 的并行解码之上加“按层预算”和“按 token 自适应阈值”，属于 LLaDA 推理加速的同期改进。
