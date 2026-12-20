# Zhong et al. 2026 — Parallelism and Generation Order in Masked Diffusion Language Models: Limits Today, Potential Tomorrow

- 目录：`data/mineru/Zhong_2026_Parallelism_and_Generation_Order_in_Masked_Diffusion_Language_Models_Limits_Tod`
- 发表处：未报告（正文未标注会议或 arXiv 编号）
- 机构：浙江大学、蚂蚁集团、上海交通大学、中国社会科学院大学、西湖大学
- 类型：评测 + 理论分析

## 问题

MDLM 宣称并行出词、任意顺序解码，但没人系统量化“到底实现了多少”。已有分析只看少量基准、把生成顺序与并行强度混为一谈，或用依赖硬件的 tokens/s 做跨设置比较。作者要把并行度与生成顺序拆成两个自由度，分别度量，并解释精度差距为何在规模上仍然存在。

## 方法

提出两个指标。平均定型并行度 $\mathrm{AFP}=n/T_{\text{eff}}$，$T_{\text{eff}}$ 为“至少有一个 token 定型”的步数，AR 约 1，一步出完为 $n$；Kendall $\tau$ 衡量 token 位置与定型步的秩相关，AR 为 1，小于 1 表示后词先定。理论上把单步并行写成条件独立分解（式 4），证明 KL 损失下界恰为条件总相关 $\mathrm{TC}(Y_S\mid X,C)$（式 5；严格分解见引理 A.1、式 11）：即使每个位置的边缘分布都最优，这块依赖信息仍无法消除，块越大下界越高。再把阈值编辑写成马尔可夫链，给出收敛与“不减速条件”（定理 A.4）：提并行会降单步耗时，却可能抬高依赖强度、增加编辑轮数，只有增益压过这一项才真加速。

## 数据与规模

8 个主流 MDLM，含 100B 的 LLaDA2-flash；58 个基准，覆盖知识、数学、推理、语言理解、Agent、代码六维；512 张 NVIDIA GPU，统一本地推理管线。AR 对照含 Qwen3 系列、o3、Gemini-2.5 Pro。

## 主结果

- 精度差距（表 1–4）：LLaDA2-flash-100B（block 32）MMLU 87.91 vs Qwen3-Next-80B 96.84，LiveCodeBench-v6 42.51 vs 61.23，AIME24 63.33 vs 87.73；但 math500 97.60 vs 91.53 反而更高。LLaDA2-mini-16B MMLU 80.58 vs Qwen3-14B 84.67。差距跨六个维度都存在，不是个别任务。
- 并行度上限的实证：LLaDA2-flash 把 block 从 32 加到 64、128，MATH 95.60→95.14→80.48，MMLU 87.91→86.75→42.13，说明超过某个并行粒度后质量断崖。OpenPangu 要拿峰值精度得用 block 4 且每步只解置信度最高的一个 token，等于退回 AFP≈1。
- 图 3：数学、推理、代码的 Kendall $\tau>0.8$，基本左到右；Agent 与自然语言理解更低。正确样本的 AFP 始终高于错误样本，且随推理推进上升。
- 图 2：同参数规模比较，接近 AR 的 MDLM 普遍使用受限块大小。
- 附录 A.7：LLaDA2-flash 基线 AFP≈3.34；开启编辑的加速模式 AFP 6.03、TPS 1302.0 vs 589.8（CruO），质量优先模式反而降 AFP。
- 附录 A.6：Sudoku 类需要“后向信息”的任务上，MDLM 先填容易格，解路径与 AR 明显不同。

## 作者承认的局限

统一管线下的分数不能当排行榜数字，也不能与原始报告直接比；OpenPangu 在无昇腾核的 NVIDIA 环境上行为可能不同，这类差异不能全算成建模差异。

## 可支撑的论点

- 现有 MDLM 的质量差距有结构性来源：并行分解的 KL 下界是条件总相关，扩大并行度只会抬高这个下界（式 5、引理 A.1）。
- 58 基准上 MDLM 整体仍落后同规模 AR，反超集中在数学等少数子集（表 1–4）。这是目前对“LLaDA 已追平 AR”最系统的反证。
- 本文认为原文说的是“质量约束下的并行度上限”，并未给出 AFP 的数值硬顶；引用时不应把它写成“AFP 不能超过某个数”。

## 可引用图

- 图 1（`images/3744cefeb17ca32952149273bbe4990991b5d730588f2b63c227756c5f8afeb9.jpg`）：AR 与 DLM 在六个维度上的整体对比，适合做综述的总览图。
- 图 2（`images/ecdebc734a2564091670579f9dc7f5fcdc9ccb139a4116cf953069ee3005d0f1.jpg`）：同参数规模下精度与块大小的对比，直接支撑“接近 AR 要靠小块”。
- 图 3c（`images/eeef633fd1718d07ecf2f308078fe3a03a9e3f2143de0494f55b645ca9954ef1.jpg`）：非重复样本的 AFP 分布，是并行度度量的定义性证据。

## 关联

批评。它正面质疑 LLaDA 主线的“并行即优势”叙事，同时用“生成—再编辑”给出路，与 I-DLM 的“保持因果”方案构成两种相反的补救方向。
