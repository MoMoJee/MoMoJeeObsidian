# Asada & Miwa 2026 — Principled Self-Correction in Discrete Diffusion: A UCB-Guided Framework for Text Generation

- 目录：`data/mineru/Principled_Self_Correction_in_Discrete_Diffusion_A_UCB_Guided_Framework_for_Text_Generatio`
- 发表处：未报告（预印本，正文未标会议或 arXiv 编号）
- 机构：日本产业技术综合研究所（AIST）、丰田工业大学
- 类型：方法（训练目标 + 推理解码）

## 问题

离散扩散在训练时去噪“被随机掩码的干净文本”，推理时却要去噪“自己上一步预测出来的 token”。这两种输入分布不同：推理错误是相关的、成片的，而训练只见过独立随机掩码。作者认为这是限制文本扩散质量的核心训练—推理差异，会带来误差累积与“流畅但事实错误”的局部最优。已有的置信度重掩码只修明显不确定的位置，容易困在局部最优。

## 方法

训练端提出 Deeper Self-Prediction（DSP）：从 $Y_t$ 预测 $\hat Y_0^{(1)}$，再按同一噪声水平 $t$ 把自己的预测重新加掩码，得到 $Y_t^{(1)}$，再预测，重复 $K$ 步；每一步都对原始 $Y_0$ 算交叉熵，总损失为各步之和。推理端把“重掩哪个 token”看成多臂老虎机：每个位置是一个臂，分数为 $V_i+C\sqrt{\log(T-t+1)/(N_i+1)}$，$V_i$ 可用 least confidence、entropy 或 margin，$C=1.5$，每步按分数重掩 top-$k_t$。主干是 Llama-3.2-1B 改造的 decoder-only 扩散模型，source 保持干净、target 双向可见；padding 与非 padding 位置分组处理。

## 数据与规模

四个条件生成任务：XSum 204,045 / 11,332 / 11,334（train/valid/test），MSNews 136,082 / 7,496 / 7,562，SQuAD 75,722 / 10,570 / 11,877，MSQG 198,058 / 11,008 / 11,022；另加 GSM8K 384,627 / 500 / 1,319。主实验 1B，另跑 3B、8B 子集。训练 32 步扩散、推理 16 步、最多生成 64 token；8×H200，单次运行。

## 主结果

- 表 1（XSum）：基线 R-L 30.92、Faithfulness 27.20；UCB-DSP 35.26、47.51；去掉 UCB 为 33.79、25.69；去掉 DSP 为 33.93、43.60。
- 表 2（SQuAD）：R-L 40.87→44.07，Consistency 63.60→76.92，Answer Consistency 60.25→71.89，Coherence 53.56→73.31。
- 表 3（GSM8K）：准确率 46.92→57.31；去掉 UCB 52.84，去掉 DSP 53.60。
- 表 4（XSum，1B/3B/8B）：完整模型在三档都高于基线；3B 的 Faithfulness 41.82→63.68。正文另称 8B 从 41.48→65.92，与表 4 的 8B 基线 50.92 不一致。
- 表 5：DSP 深度 $K=1$ 时 XSum 验证集 R-L 34.04 / Faith 44.11，$K=3$ 升到 35.41 / 48.04，$K=5$ 回落到 33.93 / 39.34。

## 作者承认的局限

主实验只在 1B 上做，3B/8B 只覆盖部分数据集；15B、30B、70B 是否同样有效未知；未做大规模预训练，只做任务微调。伦理部分承认模型继承 Llama-3.2-1B 的偏见，且更流畅的输出可能被用于生成误导内容。

## 可支撑的论点

- 让模型在训练中反复去噪自己的中间预测，再配合带探索项的 UCB 重掩码，可以同时抬高事实一致性与连贯性：XSum Faithfulness 27.2→47.5，GSM8K 46.9→57.3（表 1、表 3）。
- UCB 的探索项是关键：只用 DSP、不用 UCB 时，XSum Faithfulness 25.69 反而低于基线 27.20（表 1）。
- 本文认为，正文第 4.2 节“DSP 单独带来更大、更稳定增益”的说法与表 1 相反；引用时应以表为准，把增益归给“UCB 或两者组合”，不要写成 DSP 单独有效。

## 可引用图

- 图 1（`images/dab75528c8c8b7a2b9aba4078b0a1bab03c26de7e0555528cf11869bf51a09bb.jpg`）：DSP 训练与 UCB 解码的整体框架。
- 图 2（`images/49dfd7e8ec7b761e5b7ca96a203afdeebbedbe5e4837ec3fd8969c63d6b6c508.jpg`、`images/d90c1b6cc352d59956632d8b1fc89c1d989c5f1e3064ed8f933b00210ee53c4e.jpg`、`images/dd82a7acefd74d29e35b6a903bd37ab4fe7798557347b97e6fbc439b21ec33b9.jpg`）：随机、置信度、UCB 三种重掩码下的 token 状态演化。

## 关联

扩展/批评。它以 LLaDA 式“全掩码起步、低置信度重掩码”的采样器为对照，指出训练—推理差异并改造训练与解码，属于主线采样理论之后的修正工作。
