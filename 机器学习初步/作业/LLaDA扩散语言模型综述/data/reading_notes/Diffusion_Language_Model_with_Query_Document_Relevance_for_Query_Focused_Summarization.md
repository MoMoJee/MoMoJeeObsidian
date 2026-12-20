# Huang et al. 2023 — Diffusion Language Model with Query-Document Relevance for Query-Focused Summarization

- 目录：`data/mineru/Diffusion_Language_Model_with_Query_Document_Relevance_for_Query_Focused_Summarization`
- 发表处：未标注
- 机构：苏州大学人工智能研究院
- 类型：应用（查询聚焦摘要）

## 问题

QFS 的主流模型是 BART 变体，自回归带来长程依赖与曝光偏差；扩散语言模型 GENIE 在通用摘要上表现不错，但对 query 不敏感，文档内不同片段对摘要的贡献也被同等对待。作者要补上 query 这一条件。

## 方法

以 GENIE 为骨干（连续扩散，编码器与解码器各 6 层 Transformer，latent 维度 768、嵌入维度 128）。片段相关性：用 HLTC-MRQA 给出答案起止位置，把 s 到 e 之间的连续片段权重设为 2、其余为 1（式 1），乘到 cross-attention 的 K 上（式 3），使关键片段被整体加权而不是逐词打散。全局相关性：用 DPR 算 query 与文档的余弦相似度 R，按 $\exp(R_i)/\sum_j\exp(R_j)$ 对 batch 内样本的损失加权（式 11），只在训练时使用。推理从高斯噪声逐步去噪，末端用 clamp 取最近词嵌入。

## 数据与规模

Debatepedia 训练/验证/测试 12K/0.7K/1K，PubMedQA 168K/21K/21K；batch 64、学习率 $10^{-4}$、4×A5000 24G；参数量与训练时长未报告。

## 主结果

- 表 3：Debatepedia ROUGE-1/2/L 为 67.3/53.1/65.7，QFS-BART 65.9/51.8/64.2，GENIE 微调 65.4/51.7/63.9。
- 表 3：PubMedQA 为 46.5/21.0/35.1，GENIE 微调 45.2/19.6/33.6，QFS-BART 45.5/19.6/33.0。
- 表 4（GPT-4 排序）：两数据集的 overall 均列第 1；Debatepedia 的 fluency 列第 2，落后 QFS-BART。
- 表 7（5 名人工评分）：Debatepedia 的 query-focusing 4.07 对 3.52/3.41，overall 4.13 对 3.59/3.71；PubMedQA 的 overall 3.87。
- 表 8：高相关样本被判为高质量的占 89.3%（Debatepedia）、92.3%（PubMedQA），低相关样本为 37%、53.7%。

## 作者承认的局限

长文档难处理：信息量大，既要简洁准确又要保持 query 聚焦；扩散模型的训练与测试时间远超 BART，限制实际使用。

## 可支撑的论点

- 把 query 相关性同时写进注意力与损失，可让非自回归扩散摘要在 ROUGE 上超过同骨干 GENIE 与 BART 类基线（表 3）。
- 本文认为，Debatepedia 上 fluency 排第 2、内容保持类指标提升有限，说明收益主要来自 query 聚焦而非语言质量；相对 AR 的代价是更慢的训练与推理。

## 可引用图

- 图 1（`images/4a8fd502f799c959e0c2ec87770c330e3f5727b2ab2471fbb432ce3e348e1d8c.jpg`）：片段相关性进入 cross-attention、全局相关性进入损失的两条路径。
- 图 2（`images/981b6e93cf94f8d8386d929448ae134956ac276f9b0a65939d5426b39e5ad67d.jpg`）：QFS-DLM 与 GENIE 的训练损失收敛曲线。
- 图 3（`images/7f03f0113a76af130957926da2aeab7ab078b18798ae8b7dad2072ae5d51e00a.jpg`）：两数据集 query-document 相关性得分的核密度估计。

## 关联

应用。QFS 任务上的扩散摘要，属连续扩散应用；与 LLaDA 无直接承继，但可作为“扩散在长文本条件生成上的得失”案例。
