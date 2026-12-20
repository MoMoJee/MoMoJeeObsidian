# Arriola et al. 2025 — Encoder-Decoder Diffusion Language Models for Efficient Training and Inference

- 目录：`data/mineru/Encoder_Decoder_Diffusion_Language_Models_for_Efficient_Training_and_Inference`
- 发表处：NeurIPS 2025
- 机构：康奈尔大学
- 类型：方法 / 系统（架构与训练、采样算法）

## 问题

扩散语言模型多为 decoder-only，每个去噪步都要跑整个网络；块扩散虽支持 KV cache，却要把干净序列和加噪序列拼在一起送进同一模型，每层处理 2L 个 token，训练成本约为标准掩码扩散的两倍。作者要把“表示干净 token”与“去噪加噪 token”两类计算拆开。

## 方法

E2D2 用编码器处理干净 token（prompt 与已解码块），用轻量解码器对加噪块做交叉注意力去噪。解码器可连续调用多次，编码器只周期性更新，把编码器成本摊到多步去噪上。训练时对整个干净序列做一次块因果编码，再对整个加噪序列做一次解码，用两块自定义注意力掩码保证“加噪 token 只看本块与之前干净块”（图 2）。表 1 给出 FLOPs：同层数下 E2D2 训练 FLOPs 约为 BD3LM 的一半；推理 FLOPs 为 B·O(φ)+BT·O(θ)（表 2）。

## 数据与规模

CNN/DailyMail 摘要（80M 参数，20 编码/8 解码层，S=8）、WMT14 de-en（250M，28/4，S=4）、GSM8K（1.7B，28/14，S=4，从 Qwen3-1.7B 微调）、OpenWebText（170M，10/2，S=4，524B token）。吞吐在单张 H100 80GB、batch=1 下测。

## 主结果

- CNN/DailyMail（表 3）：E2D2 155.8 token/s，BD3LM 12 层 135.1，AR 89.1；ROUGE-L 23.9 对 23.7、22.1。
- WMT14（表 4）：E2D2 162.0 token/s，BD3LM 16 层 102.4，AR 77.6；BLEU 24.8 对 24.0、25.2。
- GSM8K（表 5）：E2D2 47.9 pass@1、102.8 token/s；BD3LM 21 层 33.2、86.6；AR 66.6、94.1。
- OWT（表 6）：E2D2 PPL 21.73，BD3LM 20.73，MDLM 22.98；训练吞吐 8.4×10^4 对 5.9×10^4 token/s，快约 40%。
- 块大小（表 7，GSM8K）：S=2 时 50.1 pass@1、34.8 token/s；S=32 时 20.9、62.2。

## 作者承认的局限

未单列 Limitations 节。结论只写：要缩小与 AR 的质量和吞吐差距，仍需进一步创新。

## 可支撑的论点

- 把干净上下文与去噪计算分离，可在同层数设定下把块扩散的训练 FLOPs 减半，并把推理吞吐提高约 15%–58%，代价是块变大时质量下降（表 1、3、7）。
- 本文认为，E2D2 的收益主要来自“编码器少调用、解码器多调用”的调度，而非新的生成目标；它说明 LLaDA 一类 decoder-only 扩散有架构优化空间，但这些实验都在 1.7B 以下，不能直接外推到 8B 级。

## 可引用图

- 图 1（`images/6d22b31d7319b24e985b8d130520d5d78f41323a1a429e75789a2cab81cbc620.jpg`）：编码器周期性更新、轻量解码器反复去噪的流程，是全文的核心机制图。
- 图 2（`images/efaf635f8550d40912b053c34663e039462d3b5222d57aee632e0c68121fe799.jpg`）：训练用的编码器/解码器注意力掩码，说明一次前向为何能并行算所有块。

## 关联

扩展。它把 LLaDA 等 decoder-only 掩码扩散的推理成本作为出发点，用编码器-解码器重排计算，并把块扩散训练成本减半；属于对 LLaDA 架构路线的直接改进。
