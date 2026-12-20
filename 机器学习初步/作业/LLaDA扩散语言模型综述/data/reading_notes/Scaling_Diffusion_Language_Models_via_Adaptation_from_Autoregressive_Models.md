# Gong et al. 2025 — Scaling Diffusion Language Models via Adaptation from Autoregressive Models

- 目录：`data/mineru/Scaling_Diffusion_Language_Models_via_Adaptation_from_Autoregressive_Models`
- 发表处：ICLR 2025
- 机构：香港大学、伊利诺伊大学厄巴纳-香槟分校、Apple、腾讯 AI Lab
- 类型：方法（从自回归权重适配扩散模型）

## 问题

此前的扩散语言模型多在 127M–1B、不到 400B token 的规模上训练，难以和同量级自回归模型公平比较；从零训练又很贵。已有的 LLaMA 到扩散模型适配会丢掉基座能力。作者要回答：能否只做少量继续预训练，就把 127M–7B 的自回归模型变成有竞争力的扩散模型。

## 方法

采用连续时间吸收式离散扩散，噪声表 $\alpha_t=1-t$，损失是只在 mask 位置计算的 $1/t$ 重加权交叉熵（式 7），为负对数似然的上界。作者把自回归目标视为特殊扩散：从右到左逐个加 mask、共 $T=N$ 步，反向即从左到右生成；差别只在 $1/t$ 权重、mask 指示、因果掩码与 shift。适配因此有三件事：attention mask annealing，把因果掩码逐步放开到双向；保留 AR 的 shift，让位置 $i$ 的输出对齐 $x_{i+1}$；去掉时间嵌入，靠 mask 数量隐式表示噪声。采样从全 mask 出发，按后验 $q(x_s\mid x_t,x_0)$ 跳转；条件任务只解码高置信 token。

## 数据与规模

DiffuGPT：GPT-2 的 127M 与 355M，FineWeb 30B token，迭代训练超过 100B；8 张 A100 80G。DiffuLLaMA：LLaMA-2-7B，SlimPajama 与 StarCoder 按 7:3 采 65B token，序列长 2048，16 个 4×GH200 节点。

## 主结果

- DiffuGPT-S 的 GSM8K 50.2，高于 GPT2-S 的 44.8（表 1，GSM8K 为微调）。
- DiffuLLaMA 7B：GSM8K 63.1 对 LLaMA2 58.6；HumanEval 单行 infilling 15.5 对 1.7；ROCStories ROUGE-1/2/L 为 23.3/5.5/21.2，对 11.6/2.1/10.5；但 TriviaQA 18.5 对 45.4（表 1）。
- 消融（GPT2-S，GSM8K-symbolic 微调）：完整离散扩散 45.4，去掉 shift 33.5，去掉 annealing 43.3；连续扩散损失只有 19.2，自回归 44.8（表 3）。
- 生成 1024 token、$T=256$ 时，DiffuLLaMA 的单批解码延迟低于自回归对照（图 4，batch=1，flash-attention 2）。

## 作者承认的局限

原文未单列 Limitations。正文承认 DiffuLLaMA 整体低于 LLaMA2，原因是只用 65B 子集；30–70B token 不足以保留通用知识；没有指令微调，加入 CoT 示例反而掉点；infilling 对照没有给自回归模型后缀信息，比较不完全公平。

## 可支撑的论点

- 不到 200B token 的继续训练就能把 127M–7B 的自回归权重转成可用的扩散模型，规模差距可以通过权重复用缩小（表 1）。
- 双向建模的收益集中在数学、代码 infilling 这类需要全局约束的任务，通用知识仍取决于数据与基座（表 1）。
- 本文认为，表 3 的连续扩散低分不能直接推出“连续扩散不适合文本”：这里从 AR 权重适配，还要额外投影成类别分布，失败含适配成本。

## 可引用图

- 图 1（`images/767e030be1c9610cafd7f5b7c6be84beda37d0830d39f073d0dcb541a8082474.jpg`）：shift、mask annealing 与扩散损失的关系，是全文适配思路的总图。
- 图 4（`images/667bedd4de5051634e66d1e279319de595e8f10b69fb11f8c6593a18108c48e0.jpg`）：不同生成长度下的单批解码时间。

## 关联

前史。Dream 7B 沿用从自回归初始化的路线，LLaDA 则从零预训练，两者构成路线分叉。
