# Rulli et al. 2026 — Attention Sinks in Diffusion Language Models

- 目录：`data/mineru/Rulli_2026_Attention_Sinks_in_Diffusion_Language_Models`
- 发表处：arXiv 预印本（解析文本未标注会议）
- 机构：罗马大学（Sapienza University of Rome）、Fastweb
- 类型：评测（注意力机制实证分析）

## 问题

掩码扩散语言模型的效率与效果已有较多评测，但内部注意力如何组织仍不清楚。自回归模型的 attention sink 通常固定在序列开头，移除后性能会崩；作者要检验双向、并行去噪的 DLM 是否也有 sink，移除是否同样致命。

## 方法

在 LLaDA-8B、Dream-7B、MMaDA-8B 上逐层逐头逐去噪步统计每个 token 收到的平均注意力，超过其余 token 均值加 $\epsilon$ 即判为 sink；主实验取 $\epsilon=3$，可过滤至少 96% 的 token。随后把 top-1/5/10 sink 的注意力置零，在 GSM8K 与 HumanEval 上比较。LLaDA 用 block size 32、生成长度 256/512；Llama-3.1-8B 作自回归对照，按最后 token 的注意力选 sink。

## 数据与规模

三个 7–8B 开源 instruct 模型；GSM8K、HumanEval；sink token 频率统计用 30 条生成、128 步、block 32。训练数据、参数量细节与算力未报告。

## 主结果

- LLaDA-8B 的 sink 会随去噪步移动，常落在标点、空白和 EOS 上；Dream-7B 多从最右 mask 向左迁移，呈位置性；MMaDA-8B 最稳定，多为序列开头的静态 sink。图 3、图 9。
- 层越深 sink 越少，常收敛到每层 1–2 个（图 4）。
- GSM8K 上屏蔽 1 个 sink，三个 DLM 掉幅不超过 1 个百分点：Dream 0.82→0.79，LLaDA 0.76→0.75，MMaDA 0.54→0.53；屏蔽 10 个才明显，LLaDA 0.55、MMaDA 0.37（表 1）。
- 同协议下 Llama-3.1-8B 屏蔽 1 个 sink 即从 0.85 掉到 0.02，HumanEval 从 0.66 掉到 0（表 1）。
- HumanEval 上 DLM 对 sink 屏蔽没有单调下降，LLaDA 0.37→0.39→0.35（表 1）；作者归因于双向注意力与只解码高置信 token 的机制。

## 作者承认的局限

纯实证，只记录现象，没有形式化理论或详细机制解释；只测 instruct 版本，未测 base 模型；只分析预训练模型，没有研究训练过程改动的影响。

## 可支撑的论点

- 掩码 DLM 的注意力组织与自回归模型不同：sink 会移动，移除后性能不崩，说明并行去噪提供了替代的信息路径（表 1、图 3）。
- 本文认为，“sink 落在语义标点”主要在 LLaDA-8B 上成立；Dream-7B 的位置性迁移提示自回归初始化仍在塑造注意力。

## 可引用图

- 图 1（`images/4c13e4145bf5159bf91c12ef3bd507e81effde12306b2684fe155fec50a364c4.jpg`）：LLaDA-8B 各去噪步的累计注意力，直接显示 sink 随步移动。
- 图 3(a)（`images/d5fef8fe113ab571ead29e243267d20a988233805ded7c4d120fc0bec7a572d2.jpg`、`images/8b752509f8c615df9126039bd4d06811314c57a00b059721d826488926d6e568.jpg`）：第 38、39 步 sink 从位置 62 跳到 88。
- 图 4（`images/df05673e456b22c72eb1e730e355f9a34d02ab8d901c0a20346ca7ee5b970e07.jpg`）：sink 强度随层与头的变化，说明深层 sink 更集中。

## 关联

扩展。把 LLaDA 当作分析对象，补上内部注意力机制的证据；与 Fast-dLLM、LongLLaDA 等系统工作互补。
