# Liu et al. 2026 — LongLLaDA: Unlocking Long Context Capabilities in Diffusion LLMs

- 目录：`data/mineru/Liu_2026_LongLLaDA_Unlocking_Long_Context_Capabilities_in_Diffusion_LLMs`
- 发表处：未标注（双栏会议格式，附 arXiv 扩展版 2506.14429）
- 机构：复旦大学、上海创智学院、上海人工智能实验室
- 类型：方法（长上下文外推与评测）

## 问题

扩散 LLM（dLLM）的规模与下游能力已有不少工作，但长上下文一直没人系统测过，也没有针对它的长度外推方法。直接拿自回归模型的外推经验套用是否成立，dLLM 在超出预训练窗口时是崩掉还是有别的行为，都不清楚。作者要回答三件事：外推时为什么稳定、NTK 类方法能否迁移、长上下文任务上谁强谁弱。

## 方法

先做现象对比：在困惑度与 NIAH 上比 LLaDA-8B / LLaDA-1.5 / Dream-v0 与 LLaMA3-8B。再用 RoPE 的周期性与单调性解释：双向注意力让 dLLM 在训练中见到 $[1-T_{\text{train}},T_{\text{train}}-1]$ 的相对位置，而自回归只见到 $[0,T_{\text{train}}-1]$，中频段能覆盖完整的正余弦周期，OOD 区域更小；但 cos 是偶函数，负相对位置并不扩大可感知距离，于是只剩"局部感知"。LongLLaDA 的做法是把 NTK 外推直接搬到推理阶段：按预训练底数 $\beta_0=5\times10^5$、$T_{\text{train}}=4$k 算出临界维 $d_{\text{extra}}=64$，缩放因子 $\lambda=10^{-4}(t/2\pi)^{d/d_{\text{extra}}}$（式 6），对 8k/16k/24k/32k 分别取 $\lambda=4/14/31/55$，不改任何权重。

## 数据与规模

模型为 LLaDA-8B-Base/Instruct、LLaDA-1.5、Dream-v0 与 LLaMA3-8B；评测用 NIAH、LongBench（4k/8k，超长部分从中间截断）、RULER（4k/8k/16k）。dLLM 采样步数默认等于输出长度，块大小 32 或 64。单张 H100 80GB，FP16（Dream 用 BF16），FlashAttention2，随机种子 2025。训练成本未报告（方法本身免训练）。

## 主结果

- NIAH：LLaMA3-8B 在 8k 内满分，超过后任何深度都取不回；LLaDA 在 4k 内 100%，4k–24k 只稳定取回最近 4k 窗口。图 2。
- 采样步数影响很大：$s=1$ 或 4 时超过 8k 完全失败，$s\ge8$ 时 16k 能取回 25% 深度、24k 约 10%。图 3。
- RULER 平均分（4k/8k/16k）：LLaDA-8B-Base 89.1/49.8/19.5，加 $\lambda=31$ 后 92.7/87.1/78.0；其中 16k 的 NIAH 从 22.0 升到 97.2。表 2。
- $\lambda=31$ 时中间深度出现 lost-in-the-middle，作者据此判断已接近实际上限；$\lambda=55$ 无法继续外推，有效扩展约 6 倍（24k）。§Context Extension。
- 任务差异：检索类与自回归相当；聚合类（变量追踪、高频词抽取）明显落后；合成 QA（SQuAD、Hotpot）反而更好。表 2。

## 作者承认的局限

未单列 Limitations。正文明确写出的有：NTK 插值在推理阶段一般只能做到 2–6 倍扩展，更长输入会因注意力熵上升而失效（§Preliminary）；$\lambda=31$ 已出现 lost-in-the-middle、$\lambda=55$ 失败（§Context Extension）；聚合任务显著弱于自回归（§Task-Driven）；NIAH 仍只覆盖最近 4k 窗口（§Long-Context Phenomenology）。

## 可支撑的论点

- 扩散 LLM 的"外推稳定"不等于"能看远"：困惑度平缓但检索只剩局部窗口，两个指标必须一起看（图 1、图 2）。
- 免训练的 NTK 缩放可以迁移到 dLLM，且缩放律仍适用，24k 内检索接近满分，说明位置编码层面的经验有跨范式通用性（表 2）。
- 本文认为，24k 的结论建立在 4k 预训练窗口与单一 RoPE 底数上，$\lambda$ 由公式直接算出、未做任务级调参；引用"6 倍扩展"时应同时注明这一条件。

## 可引用图

- 图 1（`images/10697c935c20ba8963c2094425751ee0b8ec9ef658e3430492da3fea5f256bff.jpg` 与 `images/39042799b4f20f00eda9f6aaa20f485fd71a269ed36ed5ff6918358b784a1b62.jpg`）：困惑度与检索率的双对比，是"稳定但不远视"的核心证据。
- 图 2（`images/f13c3f97feab3cfead03f39fd942522fc19a95f38804c847e38b732b72d72226.jpg`）：LLaDA-8B-Base 的 NIAH 热图，局部感知一目了然。
- 图 4（`images/d3693134a9200447eaa91cc60a5c398f636380b862cef17d7b0146e1d912035a.jpg`）：训练覆盖的相对位置区间与 OOD 区域对比，适合解释双向注意力的机制差异。

## 关联

扩展。它把 LLaDA 的上下文从 4k 推到 24k，且不改权重，属于围绕 LLaDA 的能力边界工作；后续 UltraLLaDA 把窗口推到 128K，可视为同一路线的继续。
