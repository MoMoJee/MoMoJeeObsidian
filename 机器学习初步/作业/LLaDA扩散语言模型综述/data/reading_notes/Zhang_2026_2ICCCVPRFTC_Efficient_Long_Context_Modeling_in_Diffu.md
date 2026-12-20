# Zhang et al. 2026 — Efficient Long-Context Modeling in Diffusion Language Models via Block Approximate Sparse Attention

- 目录：`data/mineru/Zhang_2026_2ICCCVPRFTC_Efficient_Long_Context_Modeling_in_Diffu`
- 发表处：未报告（正文未标注会议或 arXiv 编号）
- 机构：香港科技大学、香港大学、浙江大学、香港中文大学
- 类型：系统（训练无关的稀疏注意力算子）

## 问题

把 DLM 推到超长上下文时，双向全注意力是平方复杂度。现有免训练块稀疏方法靠固定位置先验抽样：StreamingLLM 的 A 形、MInference 的竖斜线、XAttention 的反对角。它们在分布漂移时会漏掉关键 token；SeerAttention 这类可学习门控又要额外训练。作者问：能否在降采样空间里判断块的重要性，既不训练也不依赖位置先验。

## 方法

BA-Att 先用均值池化得到块级 $\bar Q,\bar K$，在块级算 logits 与分布 $m$（式 2），按预算选 top-$\kappa$ 块，再在选中的块上跑 FlashAttention 式 Triton 核。为了分析误差，定义 oracle 块分布 $\hat m$（式 3，由全分辨率注意力聚合），并把 softmax 的 Lipschitz 性转成 logit 偏差上界：$\hat\ell_{ij}-\ell_{g_q,g_k}$ 可被块内半径 $R$ 与最大范数 $M$ 的组合 $U_{g_q,g_k}$ 控制（式 5–8）。由此得两个补救：按 $\|Q_i\|_2$、$\|K_j\|_2$ 排序后再分块（式 9–10），降低块内异质度；以及协方差补偿 $\tilde\ell=\ell+\beta\frac{1}{d}\mathrm{tr}(\Sigma^Q\Sigma^K)$（式 13），用对角方差近似把 $O(Ld^2)$ 降到 $O(Ld)$（式 14）。

## 数据与规模

语言侧用 LLaDA1.5 与 UltraLLaDA；多模态用 LLaDA-V；视频生成为 Wan2.1-T2V-14B。评测 LongBench（截到 16K）、RULER（4K–32K）、ChartQA/DocVQA/InfoVQA/RealworldQA/MMMU/MMMU-Pro、Video-MME/MLVU/MuirBench、VBench 96 条 prompt。单张 A100 80GB，Triton 块大小 128，贪心解码，稀疏度 50% 以上，配 Fast-dLLM 加速评估。

## 主结果

- 算子加速（§4.3、图 4）：相对 FlashAttention，“Ours (Sort)” 最高 6.95 倍，同设置 Flex 4.56 倍、XAttn-8 3.5 倍；加协方差补偿后仍有 5.70 倍。注意原文对 6.95 倍的长度有两种写法：§4.3 说 256K，引言与结论说 128K。
- RULER（表 3）：UltraLLaDA 4K 平均 88.37→90.06，8K 86.22→87.71；LLaDA1.5 8K 50.25→51.85，16K 15.73→26.62；同表 XAttention 在 4K 把 UltraLLaDA 的变数追踪从 100 压到 57.40。
- LongBench 16K（表 2）：LLaDA1.5 平均 31.5→31.3，UltraLLaDA 37.2→37.2，基本持平；同表 XAtt 为 28.8 与 34.9。
- 多模态（表 4、表 6）：LLaDA-V 在 VideoMME 56.07→56.56、MLVU 59.61→59.71、MuirBench 48.12→47.69；图像六项平均 59.43→59.49。
- 视频生成（表 5，50% 稀疏）：PSNR 24.08 vs SVG2 21.51，LPIPS 0.112 vs 0.173。

## 作者承认的局限

设计只针对扩散模型，迁到 AR 时如何在稀疏模式下维持因果掩码可能出新问题；协方差补偿目前是部分估计，还可再用 Triton 或低秩近似加速。

## 可支撑的论点

- 长上下文 DLM 的稀疏化可以不依赖位置先验：在降采样空间做块选择，50% 稀疏度下多项任务接近全注意力（表 2–4）。
- 稀疏注意力的收益取决于与依赖结构是否对齐；固定条纹在 RULER 的变数追踪上会灾难性失效（表 3）。
- 本文认为表 2 的“持平”说明该方法主要买效率而非质量，把它当作质量改进来引用会过度解读；6.95 倍这个数字必须带长度条件。

## 可引用图

- 图 1（`images/487168ae16cbc6b9f1cf23f19fe5ee7e46264ad7834c051220f1beb5f670952a.jpg`）：用 $L=6$、$B=2$ 的小例子画出 oracle 块分布、范数排序、池化与协方差补偿四步，适合讲机制。
- 图 2（`images/f0e91d66bc7e7f4d7566dbdc632742a31379fdc5f60243b161b2e9e888fbd8e5.jpg` 与 `images/074a40149f86ab6a0d8c143883d50a023f0102f38bc9a021d5b0dbc56048741b.jpg`）：排序前后上界与真实 logit 偏差的相关性，是“为什么排序有用”的直接证据。
- 图 4a（`images/6b23b9971942a1714432f14e61759160f5445e7cf91692db4b1fac904bd9cfbe.jpg`）：A100 上 16K–256K 的算子加速曲线。

## 关联

应用。属于 LongLLaDA、UltraLLaDA 之后的系统层扩展，把“长上下文”从训练问题转成注意力算子问题；与 Focus-dLLM、Sparse-dLLM 等缓存路线互补。
