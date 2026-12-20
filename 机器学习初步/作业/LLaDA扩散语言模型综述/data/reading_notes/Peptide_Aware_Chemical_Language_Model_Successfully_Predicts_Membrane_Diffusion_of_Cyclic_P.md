# Feller & Wilke 2024 — Peptide-Aware Chemical Language Model Successfully Predicts Membrane Diffusion of Cyclic Peptides

- 目录：`data/mineru/Peptide_Aware_Chemical_Language_Model_Successfully_Predicts_Membrane_Diffusion_of_Cyclic_P`
- 发表处：bioRxiv 预印本（2024-11-21 版，doi:10.1101/2024.08.09.607221，未经同行评审）
- 机构：The University of Texas at Austin（综合生物学系、跨学科生命科学）
- 类型：应用（化学语言模型预测环肽膜渗透）

## 问题

小分子药物与天然线性肽的膜渗透预测已有较多模型，但带非天然氨基酸、N-甲基化、PEG 化或环化的治疗肽缺少可用的预训练语言模型。蛋白语言模型的词表只覆盖天然残基，图神经网络类工作又多随机划分训练/测试，化学空间重叠会高估泛化。作者要建一个能编码修饰肽、并在分布外肽上验证的化学语言模型。

## 方法

PeptideCLM 是 BERT 式 RoFormer：6 层、12 头、768 维、FFN 3072，共 44M 参数，上下文 768。自定义 SMILES tokenizer（581 个化学 token + 5 个特殊 token）处理多字符离子与括号 motif。预训练用 15% 掩码的 MLM，80/10/10 替换策略，在 23M 分子（12M 小分子 + 11M 肽，其中 10M 为 CycloPs 生成的修饰肽）上训练。下游把语言模型头换成回归头，在 CycPeptMPDB 的 PAMPA 子集上预测 $\mathrm{Log}P_{exp}$；用预训练嵌入做 k-means 六簇，leave-one-cluster-out，每折 5-fold，阈值 $-5.5$ 二分类，报告 ROC-AUC、PR-AUC、RMSE。

## 数据与规模

预训练 23M 分子，约 4.6B token（作者按参数量的约 100 倍估算）；下游数据库含近 7,500 条环肽，筛出 PAMPA 记录后使用，具体条数未报告。训练在 8×AMD Radeon RX 5700 XT 上做数据并行，微调可在单卡并行多折。

## 主结果

- 表 1（六簇留一，5-fold 均值）：PeptideCLM Full 23M 的 ROC-AUC 0.781±0.067、PR-AUC 0.738±0.161、RMSE 0.742±0.214；最好的 ChemBERTa-2 MTR 77M 为 0.743、0.696、0.724；ChemBERTa-1 为 0.701、0.670、0.714；随机初始化 0.666。
- 表 1：只用肽预训练的 11M 版 ROC-AUC 0.773，只用小分子的 12M 版 0.770，说明加肽数据有增益，但幅度不大。
- 表 1：RMSE 并非最好。Peptide-only 0.723、ChemBERTa-2 MTR 10M 0.705，都低于 Full 的 0.742，分类指标与回归误差不同步。
- 图 4（预训练损失/宏平均准确率）：小分子模型下降最快、准确率最高，肽模型最慢；混合数据居中，作者解释随机生成的肽使手性等 token 不可从上下文推断。

## 作者承认的局限

受二次注意力限制，上下文只能到 768；预训练数据未必覆盖全部天然与合成修饰；SMILES 对大型复杂肽仍显冗长，未来可试图 Transformer；公开环肽数据有限；架构还可试 pre-LN、线性注意力；未在随机划分上与 Li 等人的结构模型直接比较，因为对方模型未公开。

## 可支撑的论点

- 在按化学空间聚类留出的环肽测试集上，领域内肽预训练比单纯扩大小分子数据更有效：Full 23M 的 ROC-AUC 0.781，高于 ChemBERTa-2 MTR 77M 的 0.743（表 1）。
- 分类提升不等于回归更准，Full 的 RMSE 0.742 反而高于 Peptide-only 的 0.723（表 1）。
- 本文认为，这篇与 LLaDA 无关：标题里的 “diffusion” 指跨膜物理扩散/渗透，模型是 BERT 式掩码语言模型，没有前向加噪、反向去噪或并行解码；它只能作为综述中“扩散一词歧义”的例子，不应放进 LLaDA 技术谱系。

## 可引用图

- 图 2（`images/e2f2d154a3103da25a9353d4e96cb3e355a845e47b83fe9565d2b22114c530f8.jpg`、`images/d66c35a91f4dba336cb64a84dadeb501b6edcdd4c9e7b90e9b93c4ff94a0a2ed.jpg`）：三肽的 SMILES、token 化与 BERT 式结构。
- 图 3（`images/8aa6b8c0f490d1619e62ab30fbf93f86bb831a0f8b4b003cd5cf88269949ad6b.jpg`）：预训练 MLM 与下游回归微调的流程，可直接看出没有扩散过程。

## 关联

无关（同名“扩散”）。若综述要保留，只能放在“术语辨析”或“应用旁支”，不属于 LLaDA 的前史、同期、扩展或批评。
