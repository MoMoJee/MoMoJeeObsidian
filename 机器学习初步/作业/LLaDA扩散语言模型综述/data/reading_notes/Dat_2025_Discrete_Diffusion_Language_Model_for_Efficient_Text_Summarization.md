# Dat et al. 2025 — Discrete Diffusion Language Model for Efficient Text Summarization

- 目录：`data/mineru/Dat_2025_Discrete_Diffusion_Language_Model_for_Efficient_Text_Summarization`
- 发表处：arXiv 预印本（PDF 未标注会议）
- 机构：VinUniversity、Nanyang Technological University
- 类型：应用（条件长文本摘要）

## 问题

离散扩散在无条件建模上有进展，但条件长文本生成几乎未被评测。D3PM、DiffusionBERT、RDM 在 CNN/DailyMail 与 Arxiv 上 ROUGE 为 0：随机吸收噪声与 Transformer 编解码器不匹配，目标越长越不可控。

## 方法

保留吸收态前向，但把掩码概率改成语义感知：把完整目标序列送入编码器，取 [CLS] 对各 token 的注意力 $a_i$，令 $P_t=t/T-(1-t/T)a_i$，重要 token 被吸收得慢。另加 [CLS] 余弦相似损失对齐源与目标（目标侧 detach），总损失为变分下界、相似损失与交叉熵。骨干提出 CrossMamba：用编码器输出生成 Mamba 的 $B_c,C_c,\Delta_c$，与普通 Mamba 输出拼接，替代 cross-attention；编码器只在反向过程前向一次。

## 数据与规模

Gigaword、CNN/DailyMail、Arxiv 三个摘要集，另有 QQP 消融。Transformer 骨干约 90M 参数，Mamba 骨干约 85M，编码器与解码器各 8 层。训练 $T=50$，评测 $T=10$，100k 步，学习率 $5\times10^{-5}$，2×RTX 3090。训练 token 数与总算力未报告。

## 主结果

- CNN/DailyMail：语义感知 R1/R2/R-L 为 32.8/9.5/29.6，CrossMamba 为 23.8/5.3/21.1；D3PM、DiffusionBERT、RDM 均为 0。表 1。
- Gigaword：语义感知 37.2/13.2/35.4，CrossMamba 35.5/10.6/33.7；BART 为 38.6/19.5/35.7。表 1。
- Arxiv：CrossMamba 21.4/4.3/20.4；语义感知仍为 0。表 1。
- CNN/DailyMail 解码速度（相对 BART）：CrossMamba 10 步 4.10×、2 步 15.20×；语义感知 10 步 2.10×、2 步 7.92×。表 3。
- 去掉相似损失，CNN/DM 的 R1 降 6.6、R2 降 3.8、R-L 降 5.8；不 detach 目标 [CLS] 也全面下降。表 8。

## 作者承认的局限

整体仍落后自回归；噪声调度器次优，作者怀疑与编码器可训练性有关，建议用蒸馏改进；对超长序列（Arxiv）失效；需要更结构化的调度，例如只对最重要 token 使用注意力权重。

## 可支撑的论点

- 语义感知的掩码顺序把 CNN/DailyMail 的 R1 从 0 提到 32.8（表 1）。本文认为，失败至少有一部分来自噪声顺序与任务结构不匹配，而不是扩散范式本身不可用。
- 本文认为，正文第 4.1.1 节把表 2 中 Reference 行的 4.15/4.31 写成本模型分数，与表格不符；引用时应以 Semantic-Aware 的 3.41/3.63 为准。

## 可引用图

- 图 1（`images/a4aa4b5f5752143e6a03411455ebc2441bd03ef3cba41470e1d440f452bc3708.jpg`）：语义感知噪声示意，重要 token 更难被 [MASK]。
- 图 2（`images/e311b58c00468e7d15e0882e0726b87e14386e69f29d6154c002761b73489b07.jpg`）：编码器–解码器与 CrossMamba 结构。

## 关联

应用。它把吸收态掩码扩散用于长文本摘要，规模 85–90M，不是 LLaDA 级别；对主线的作用是提供“掩码顺序可按语义重排”的应用证据。
