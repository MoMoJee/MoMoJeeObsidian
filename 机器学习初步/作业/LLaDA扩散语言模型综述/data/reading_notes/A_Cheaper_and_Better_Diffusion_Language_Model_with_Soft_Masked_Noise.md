# Chen et al. 2023 — A Cheaper and Better Diffusion Language Model with Soft-Masked Noise

- 目录：`data/mineru/A_Cheaper_and_Better_Diffusion_Language_Model_with_Soft_Masked_Noise`
- 发表处：转换稿未标注会议或期刊；PDF 创建于 2023-12，参考文献最新到 2023 年
- 机构：Georgia Institute of Technology、Meta GenAI、Stanford University
- 类型：方法

## 问题

连续扩散语言模型把 token 映到嵌入空间后对所有位置均匀加高斯噪声，再用 kNN 取整回词表；这套做法不区分词在句中的重要性，维度一高就训练不稳，也难以直接接上 BERT 一类预训练编码器。作者要在保留扩散式迭代去噪的前提下，把“哪些词先被破坏”变成可控的语言学先验，并绕开取整。

## 方法

输入句子先经嵌入层得到 $X_0$。作者用 tf-idf 与词熵归一化后相加得到词重要性 $I(w)$，按重要性把词分进 $m=3$ 个桶，重要词所在的桶更早接受 soft-mask 高斯扰动；噪声量由平方根 schedule 的 $\beta_t$ 控制。反向过程用 Transformer 逐步去噪，每个扩散步都经线性层直接输出词表分布，并以加权交叉熵对原句和当前被掩码句计算损失，权重 $\gamma_t=(T-t)/T$。接入 BERT 时冻结其参数，只训练转移网络；可控生成在中间隐变量上做分类器梯度引导，再用 MBR 解码选句。

## 数据与规模

E2E 数据集 5 万条餐厅评论。主模型 80M 参数，隐维 128，序列长 64，扩散步 $T=500$，词桶数 3；BERT-base 约 110M 且冻结。训练 20,000 步，batch 32，学习率 $3\times10^{-4}$，4 张 A100 训练、单卡采样。评测为 5 个可控生成任务，每个任务 200 个控制目标、每个目标 50 个样本。

## 主结果

- Semantic Content 准确率 81.9，Diffusion-LM 81.2；接 BERT 后 82.9 对 77.4。POS 91.6 对 90.0，接 BERT 92.9 对 86.2。表 1，E2E 验证集，五任务同协议。
- 训练时间 3.4 h，Diffusion-LM 8.0 h；生成 50 个样本 68 s 对 80 s；接 BERT 为 4.8 h/700 s 对 15.2 h/920 s。表 2。
- 噪声消融（Semantic Content）：高斯 75.3、随机掩码 78.8、按 POS 80.4、按熵 81.1、按词相关度 80.8、熵+相关度 81.6；Fluency 分别为 3.01、2.67、2.58、2.44、2.52、2.38。表 4。
- 目标消融：CE-BERT 82.9 对 L2-BERT 80.1（Semantic Content），POS 92.9 对 89.4，Syntax Tree 89.7 对 84.1。表 5。
- 人工排序（越低越好）CE-BERT 1.32，Diffusion-LM 2.89；ICC1k 0.63，3 人/句。表 3。

## 作者承认的局限

只用了词相关度和词熵两类语言学信号，其他结构未探索；只在 80M Transformer 与 BERT-base 上验证，没有更大预训练模型；只做可控生成，未覆盖其他下游任务。

## 可支撑的论点

- 在 E2E 五个可控任务、80M 规模上，软掩码加直接词表交叉熵的准确率高于连续高斯 Diffusion-LM（Semantic Content 81.9 对 81.2），训练时间 3.4 h 对 8.0 h（表 1、表 2）。
- 在 Semantic Content 上，熵+相关度掩码 81.6 对随机掩码 78.8，差距 2.8 个点；接 BERT 后相对 Diffusion-LM+BERT 的差距为 5.5 个点（82.9 对 77.4）。本文认为后一差距主要来自绕开 kNN 取整、使 BERT 可用，词重要性排序本身的贡献有限（表 1、表 4）。

## 可引用图

- 图 1（`images/ed669b2d3ba7ac4bd193cfb4e8226bcbd97e2e11d104289f14778055cdb5d4b3.jpg`）：前向按重要性软掩码、反向先易后难的完整流程，适合说明早期文本扩散的噪声设计。

## 关联

前史。它把掩码式破坏和直接 token 预测引入文本扩散，是 LLaDA 之前的一支；但它仍在连续嵌入空间做软掩码，未采用 LLaDA 的离散吸收态与 $1/t$ 加权。
