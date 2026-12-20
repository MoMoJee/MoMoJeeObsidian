# Gong et al. 2023 — DiffuSeq: Sequence to Sequence Text Generation with Diffusion Models

- 目录：`data/mineru/DiffuSeq_Sequence_to_Sequence_Text_Generation_with_Diffusion_Models`
- 发表处：ICLR 2023
- 机构：上海人工智能实验室 Shark-NLP、香港大学
- 类型：方法（连续空间的条件扩散）

## 问题

文本扩散多停在无条件生成，或用额外分类器做属性控制；Seq2Seq 的条件是整句，不可能为每个任务训练分类器。如何用 classifier-free 的方式在连续空间做句到句的条件生成，此前没有专门工作。

## 方法

把源句与目标句的嵌入拼接为 $z_0$，前向只对目标段 $y$ 加高斯噪声（partial noising），源段保持干净；反向用 Transformer 同时看 $x$ 与 $y_t$，条件由输入本身给出，不需分类器。VLB 化简为对 $y_0$ 的 MSE 加嵌入正则（式 2）。训练用 importance sampling（式 3），按各步损失大小分配采样。采样时每步做 rounding，并把源段替换回原嵌入（anchoring）；再用 MBR 从 10 个候选中按 BLEU 选优。作者给出与 AR、fully-NAR、iter-NAR 的分解对比（式 4–9），把 DiffuSeq 视为 iter-NAR 的推广。

## 数据与规模

四个任务：开放域对话（Commonsense Conversation，300 万+ 对）、问题生成（Quasar-T 处理为 119K）、文本简化（677K）、复述（QQP，147K）。12 层、12 头、d=128、T=2000、最大长度 128；4×A100 训练；参数量未报告。

## 主结果

- 表 1（问题生成）：BLEU 0.1731，Transformer-base 0.1663、GPT2-large 0.1110、LevT 0.0930；R-L 0.3665 对 0.3441。
- 表 1（文本简化）：BLEU 0.3622，GPVAE-T5 0.3392；R-L 0.5849 对 0.5828。
- 表 1（对话）：R-L 0.1056 高于 GPT2-large 的 0.1002，BLEU 0.0139 低于 Transformer 的 0.0189；self-BLEU 0.0144、div-4 0.9971，句子级多样性优于四个 AR 基线。
- 表 1（问题生成）：dist-1 0.9056，低于 GPT2-base 的 0.9602，句内词汇多样性仍落后。
- 图 3：|S|=1 或 3 时落后 GPT2，候选数增大后反超；图 6：推理降到 1000 步时 BLEU 高于 GPT2-large，速度接近。

## 作者承认的局限

未单列 Limitations。正文承认：慢采样是扩散模型的主要顾虑（§4.3）；token 级选择仍不如预训练 GPT2，需预训练等手段改进（§4.2）；质量依赖 MBR，要多次采样。

## 可支撑的论点

- classifier-free 的连续扩散可以在四个 Seq2Seq 任务上接近或超过同规模 AR 与 iter-NAR（表 1）。
- 本文认为，对话 BLEU 与问题生成的 dist-1 说明其优势主要在句子级多样性，单句质量仍受连续嵌入舍入与步数限制。

## 可引用图

- 图 1（`images/5b263dbc7aa9c4ae86635b8d1e5ff64990f79b9f313b9817cfbd5cb3f11208d4.jpg`）：无条件、分类器引导、无分类器引导三种设定。
- 图 2（`images/2c367bc81d4c3bf1b0a697265c90b7b5506cf7a8f2ff7acff529c2f88095dbfb.jpg`）：源段不加噪、目标段逐步加噪的流程。

## 关联

前史。连续空间 Seq2Seq 扩散的代表，DiffuSeq-v2 的直接前身，也是 QFS-DLM 所用 GENIE 一类工作的对照基线。
