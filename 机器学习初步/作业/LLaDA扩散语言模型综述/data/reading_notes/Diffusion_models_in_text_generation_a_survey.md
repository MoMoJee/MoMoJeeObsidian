# Yi et al. 2024 — Diffusion models in text generation: a survey

- 目录：`data/mineru/Diffusion_models_in_text_generation_a_survey`
- 发表处：PeerJ Computer Science（DOI 10.7717/peerj-cs.1905）
- 机构：浙江工业大学计算机科学与技术学院；香港大学教育学院
- 类型：综述

## 问题

2022 到 2023 年文本扩散论文增长很快，已有综述多按“离散 / 连续”技术线分类。作者认为还缺少按任务组织、并把扩散模型与预训练语言模型逐项对照的梳理。

## 方法

在 Google Scholar、IEEE Xplore、Web of Science、arXiv 检索“diffusion model”“text generation”“NLP”“pre-trained language model”等词，排除视觉、音频应用。正文按任务分三类：条件生成（文本驱动、细粒度控制）、无约束生成、多模式生成；表 2 按噪声计划、采样、连续或离散空间、是否自回归、是否用预训练逐篇对照。比较部分从生成方式、离散文本处理、时间复杂度、多样性四个维度展开（表 3）。展望列了零样本、多模态、与预训练模型结合、加速采样、嵌入空间设计五条。

## 数据与规模

文献综述，没有自建实验，未报告参数量、训练 token 与算力。

## 主结果

- 表 4：64 步时 DiffusionBERT 推理 4.25 秒，GPT 为 1.55 秒；Diffusion-LM 用 2000 步时 83.67 秒。
- 表 5：IWSLT14 DE-EN 上 AR-DIFFUSION 的 BLEU 35.62 高于 Transformer 32.62；DiffuSeq 27.03、SeqDiffuSeq 28.65；WMT14 EN-DE 上 Difformer 26.5 与 Transformer 26.37 基本持平。
- 图 8：XSUM、E2E 上 GENIE 与 AR-DIFFUSION 的 Self-BLEU 低于 BART，PersonaChat 上 Distinct-1/2 更高，作者据此认为扩散模型多样性更好。
- 表 3：预训练模型通常自回归，扩散模型通常非自回归。

## 作者承认的局限

没有单列 Limitations。展望承认收敛慢、训练时间长、采样效率低，嵌入空间可能塌缩，讨论时间复杂度的研究仍少。

## 可支撑的论点

- 截至 2023 年，文本扩散的结果集中在中小规模、单任务验证，还没有与同规模自回归模型全面可比的预训练模型（表 4、表 5）。
- 本文认为，这份综述把“扩散 + 预训练语言模型”单列为一条方向，实际预告了 LLaDA 的路线；但它把连续与离散扩散并列，没有区分二者在似然和可控性上的代价。

## 可引用图

- 图 1（`images/44835a7a3a953e006d1e35f8cfdfddd8921484b4a50d23a6198716ab0c76d7eb.jpg`）：按时间排列的模型谱系。
- 图 3（`images/019c53e271a6315e71b356254b182e0ffbfe34b98d32332627436580e7c91a3c.jpg`）：条件、无约束、多模式三类任务的划分。

## 关联

前史（领域地图）。它记录了 LLaDA 之前人们按什么口径分类、把“扩散与预训练模型结合”放在什么位置，可用于支撑综述里“LLaDA 出现前的任务版图”一节。
