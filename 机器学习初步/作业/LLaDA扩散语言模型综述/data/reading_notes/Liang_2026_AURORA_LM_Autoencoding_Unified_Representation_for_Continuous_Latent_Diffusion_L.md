# Liang et al. 2026 — AURORA-LM: Autoencoding Unified Representation for Continuous-Latent Diffusion Language Modeling

- 目录：`data/mineru/Liang_2026_AURORA_LM_Autoencoding_Unified_Representation_for_Continuous_Latent_Diffusion_L`
- 发表处：未标注（arXiv 格式，含项目页与代码链接）
- 机构：南京大学 PRLab、南洋理工大学 S-Lab、帝国理工学院
- 类型：方法（连续隐空间扩散语言模型）

## 问题

图像、视频、音频都已转向连续隐空间建模，文本仍以离散 token 为主。已有的连续语言模型有两个来源：直接对词向量去噪（Diffusion-LM、PLAID），或把编码器特征压扁成平滑隐向量再扩散（LD4LG、COSMOS、Cola-DLM）。后一类做法让分布好学，代价是丢掉恢复原词所需的细节。作者认为这种"为了迁就生成模型而压缩表示"的取舍不该默认成立，应该保留高容量可解码隐表示，反过来改造扩散模型去适应它。

## 方法

两阶段，先建表示再学分布。第一阶段用 Query-based 编解码器：$N$ 个共享初值的 query 逐层读取逐步变长的 token 前缀（位置 $i$ 只看前 $\lceil iL/N\rceil$ 个 token），得到 $N\times D$ 的隐序列，天然带前缀因果序；解码器用 $L$ 个 query 只读对应隐前缀，重建 token logits，损失为 token 交叉熵（式 4），并加 token embedding dropout（0.3）与 latent dropout（0.6）。隐序列标准化后冻结编码器，第二阶段用 block-causal 去噪 Transformer 做 flow matching：块间从左到右、块内并行，块因子化见式 7，路径为式 8，预测干净隐块。为学全宽目标又不让噪声通道占满容量，只对噪声输入加低秩瓶颈（$D_b=128$，式 9），输出仍是全宽 $D$；训练用干净前缀与双流掩码一次并行算所有块条件（式 10）；噪声采样按隐宽校准（tan-d，$d=7$）；再加 self-trajectory consistency，用 EMA 模型对齐相邻去噪步的干净隐预测（式 12–15）。

## 数据与规模

小模型 AURORA-LM-S：去噪器 130M（系统合计 267.8M），OpenWebText 上 1024 token 序列，去噪器 25 万步；XSum 30 万步；自动编码器 10 万步、约 43 EFLOPs。大模型 AURORA-LM-L：去噪器 1.01B，约 1500 EFLOPs，294.7B token 混合语料（54.7% 网页、17.1% 书籍百科、28.2% 学术与数学），512 token 序列，59 万步。全部在 Ascend NPU 上完成。

## 主结果

- OpenWebText 无条件生成（1024 token，1000 样本，64 步 SDE-DPM++，SC-CFG=4）：Gen-PPL 23.56、MAUVE 0.890；ELF-B 为 24.11 / 0.229，AR 为 39.40 / 0.851，MDLM 121.36 / 0.668。表 2。
- XSum 摘要（32 步 ODE，CFG=2.0）：R-1 36.6、R-2 13.4、R-L 28.9，高于 ELF-B 的 36.0 / 12.2 / 27.8。表 3。
- 1B 规模九任务宏平均 32.6，Cola-DLM（1.8B）25.1，九项全胜；MMLU 22.2 对 19.6，HellaSwag 18.4 对 5.7。表 4。
- 隐宽 $D=1024$ 最优（$d=7$ 时 MAUVE 0.839）；$D=128$ 仅 0.509。表 11。
- 块大小 $Q=4$ 时 MAUVE 0.909，$Q=16$ 为 0.815，$Q=64$ 降到 0.631。图 7(b)。
- 一致性项在 8 步采样时把 MAUVE 从 0.116 提到 0.672，步数增多后差距收窄。表 16(a)。

## 作者承认的局限

未单列 Limitations。正文明确写出的比较限制有：Cola-DLM 未重训，训练配置不算匹配（§A.2.4）；XSum 的基线数字直接取自 ELF，仅在评测管线一致（§A.2.7）。另外序列压缩 90% 时 MAUVE 0.807 已低于满序列 0.815，作者据此在实验中不用压缩（§4.1.1）。

## 可支撑的论点

- 连续隐空间路线在相近骨干规模下可以超过离散扩散：130M 去噪器的 Gen-PPL 23.56，远低于 92M MDLM 的 121.36（表 2），说明"必须用离散 token"不是语言生成的硬约束。
- 本文认为，表 2 的 MAUVE 0.890 与 ELF-B 的 0.229 差距过大，主要可能来自 ELF-B 在该评测管线下的采样配置差异；引用时宜同时给出 Gen-PPL 与 MAUVE。

## 可引用图

- 图 2（`images/fd3fa00c4feff5643870d6d27a0670583d7a35f1529a0e3ce9468fa844bd2331.jpg`）：四类语言生成范式的对照（自回归、掩码离散扩散、词向量扩散、隐空间扩散），适合综述开头的分类图。
- 图 3（`images/875280a80b0cd3b3d0e93ac1375edcbf159eec553596e93d01e2edbed76c06f5.jpg`）：编码器—解码器与块因果去噪器的完整流程，含推理时 KV 缓存。
- 图 1（`images/fc19d69f119cd7cd9fcc79a9f4fa259141374b1a41ca01fa7a60ac132c207ace.jpg` 与 `images/347b0f6d5dceb6a8f30b57fac65018680eb68f1199faa19ad393939b3ccfc111.jpg`）：两个尺度的汇总雷达图与九任务对比。

## 关联

批评。它直接反对"压缩隐表示以降低扩散难度"这一主流折中，并以此论证文本不必停留在离散 token 上；相对 LLaDA 主线，它提供的是另一条连续隐空间路线的同期对照。
