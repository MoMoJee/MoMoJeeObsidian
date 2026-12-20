# Gao et al. — TWDT: Training-free word-level controllable diffusion model for text generation

- 目录：`data/mineru/TWDT_Training_free_word_level_controllable_diffusion_model_for_text_generation`
- 发表处：未报告（Elsevier 期刊排版，正文未印刊名与年份）
- 机构：浙江工业大学计算机科学与技术学院
- 类型：应用（受控文本生成）

## 问题

受控文本生成通常要微调预训练模型、改结构或加解码后处理。扩散模型本可在推理期编辑潜变量实现细粒度控制，已有扩散文本模型却没有用上。在术语严格的医学文本上，它们会出现“属性泄漏”和“过度生成”。

## 方法

以 GENIE 式连续扩散为骨干，用 cross-attention 接收特征词表示，另加推理期的 Alignment and Word Evaluation（AWE）模块。默认在 $t=T/2$ 按句法切成子句，用 Sentence-BERT 算子句与特征词的余弦相似度取最匹配者；低于句级阈值 $\tau_s$ 的子句判为冗余，其潜表示替换为高斯噪声并重跑去噪（式 5）。通过后逐词与匹配特征词算相似度，低于词级阈值 $\tau_w$ 的词同样替换（式 6），再从 $t=T$ 去噪。两阈值均取 0.15，每个输入生成 5 个候选取最高分。

## 数据与规模

自建牙科数据集，来自杭州口腔医院，覆盖 35 种疾病、11 项检查，838 训练 / 160 测试；另用 WebNLG v3.0 与 CommonGen。Transformer-Base，64 维扩散嵌入，20,000 次迭代。参数量与训练 token 数未报告。

## 主结果

- 表 2 牙科（三次随机划分均值）：BLEU-4 32.7，GENIE 27.9、DiffuSeq 27.5；NETD 0.675（越低越好，GENIE 0.690）。
- 表 3 WebNLG：BLEU-4 7.3（Latent Diffusion 6.5），NETD 0.826（0.849）。
- 表 4 CommonGen：BLEU-4 15.8，低于 T5-Base 的 18.0 与 AR-Diffusion 的 16.4。
- 表 7 消融（牙科）：不加 AWE 的 NETD 0.693，只加对齐 0.683，只加词级 0.680，两者合用 0.677。
- 表 8：AWE 在 $t=0.5T$ 最佳（NETD 0.677），过早或过晚都接近不加。

## 作者承认的局限

正文末尾列的是后续方向而非严格限制：多语言、外部知识图谱、自适应阈值、与大模型结合均未做；数据不公开。

## 可支撑的论点

- 在低资源、术语严格的领域，推理期对潜变量做“对齐 + 噪声替换”可在不训练控制模块的情况下压低过度生成（表 2、表 7）。
- 该方法替代不了数据驱动的通用生成：CommonGen 上仍低于 T5-Base（15.8 对 18.0，表 4）。

## 可引用图

- 图 2（`images/e7e313e1553dc65be2d1d6080b2f4dc6f2ba21759c3beacbe36b21f142f6b4fe.jpg`）：骨干与 AWE 的数据流。
- 图 3（`images/892a7d136d04945c07578e98140750d88d6b64e08e7efb7326be15463431cb78.jpg`）：两级阈值过滤。
- 图 1（`images/4fa71273128e3f1b995b124c0051cbdb23a81261ebdde8e35b6eae2f2892915d.jpg`）：属性泄漏与过度生成病例。

## 关联

应用。属连续扩散文本的可控生成一支，与 LLaDA 无直接继承；“推理期编辑潜变量”可与掩码扩散的重掩码对照。
