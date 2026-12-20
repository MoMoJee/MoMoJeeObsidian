# Li et al. 2026 — Arg-LLaDA: Argument Summarization via Large Language Diffusion Models and Sufficiency-Aware Refinement

- 目录：`data/mineru/Li_2026_Arg_LLaDA_Argument_Summarization_via_Large_Language_Diffusion_Models_and_Sufficien`
- 发表处：未标注（含 Ethics Statement 与 Limitations 小节）
- 机构：曼彻斯特大学、帝国理工学院、Imperial Global Singapore
- 类型：应用（以 LLaDA 为骨干的论点摘要生成）

## 问题

论点摘要（KPA）研究多集中在第一阶段——抽取 claim 与 evidence 并聚类，第二阶段"把结构化论点写成摘要"做得少。现有做法是端到端自回归模型或提示 LLM 一次成稿，生成后没有修正机制；贪心解码偏向高概率 token，容易产生无依据内容，也难控制冗余和 claim–premise 结构。作者要的是一套能在成稿后定位并重写问题片段的方法。

## 方法

输入 $N$ 组 claim–evidence 对，输出一段摘要。用 LLaDA 的掩码扩散目标微调：随机掩掉参考摘要的 30% token，只在这些位置算交叉熵（式 4）。采样从全掩码开始迭代去掩码，每步算两种信号：token 置信度 $1-\mathrm{Conf}$，以及片段充分性 $1-\mathrm{Suff}$，合成掩码分布 $p_{\text{mask}}(i)\propto(1-\mathrm{Conf}(s_i))+\gamma(1-\mathrm{Suff}(s_i))$（式 6），按此重采样要改写的 token。充分性由句子级（长句降到小句级）模块判定"是否被 claim–evidence 支持、是否与其他片段重复"，有两条实现：few-shot CoT 提示，和一个 RoBERTa-base 二分类器（输入拼接片段、claim、evidence，式 5），训练标签由幻觉、矛盾、遗漏三类受控扰动自动生成。充分性信号只在推理用，训练仍是随机掩码。

## 数据与规模

骨干为 8B LLaDA checkpoint（沿用架构与噪声调度），微调 batch 32、AdamW、线性衰减、按验证集 BLEURT 早停，2 张 A100 80GB、FP16。数据集：ArgKP 约 27k 标注对、31 个议题，按 28:3 划分；ASE 为作者扩展的端到端基准。RoBERTa-base 分类器单独训练。训练 token 数与总 GPU 小时未报告。

## 主结果

- ArgKP：R-1 0.525、R-2 0.271、R-L 0.453、BLEURT 0.658、BERTScore 0.834，五项均高于微调 LLaDA（0.501 / 0.267 / 0.428 / 0.629 / 0.813）与 Gemini 2.5（0.468 / 0.245 / 0.436 / 0.637 / 0.823）。表 2。
- ASE：R-1 0.363、R-2 0.138、R-L 0.349 三项最高；BLEURT 0.580 低于 DeepSeek-R1 的 0.587，BERTScore 0.741 低于 Gemini 2.5 的 0.744 与 DeepSeek-R1 的 0.746。表 2。
- 人工评测（5 分制，3 名标注者）：Coverage 4.7、Faithfulness 4.6、Conciseness 4.4，对应 Gemini 2.5 为 4.5/4.4/4.2，DeepSeek-R1 为 4.4/4.3/4.1；Krippendorff's α 为 0.69/0.74/0.66。图 2、表 3。
- 迭代轮数：0→1 提升最大（R-L 0.429→0.448、BLEURT 0.629→0.650），到 3 轮为 0.453/0.658/0.834，收益递减。表 4。
- 去掉充分性诊断，R-L 由 0.453 降到 0.428；仅 CoT 0.451，仅分类器 0.447，两者合用最好。表 5。

## 作者承认的局限

Limitations 明确写两条：人工评分带主观性，标注者对"充分性""冗余"的理解差异会影响一致性；数据集部分议题含争议或敏感内容，虽非研究重点。§3.3 另提到 CoT 提示的效果依赖模型规模与提示质量，输出会有波动。

## 可支撑的论点

- 掩码扩散的价值不只在并行，而在于"生成后可定点重写"：把外部判据接到重掩码分布上，就能只改有问题的片段而保住其余文本（式 6、表 4）。
- 本文认为，摘要类指标的提升主要来自重写循环而非 LLaDA 骨干本身——迭代 0 轮（0.429）已与微调 LLaDA（0.428）持平，第 1 轮才拉开差距（表 4），因此该文不能当作"扩散优于自回归"的证据；表 2 中零样本 LLaDA 的 ArgKP BERTScore 0.921 反而高于所有模型，正文未解释这一异常值。

## 可引用图

- 图 1（`images/9623aab8a9a4c7343a4ab8e928e2a281718e69d9fa83eb3d85c2b9d57a802d4b.jpg`）：训练随机掩码、推理按充分性选择性掩码的两段流程，适合说明"训练/推理掩码策略分离"。
- 图 2（`images/8ab1870fe6682d15abc703f3bf3f48332aca3cd8624f0358c39cf4556f9c6ceb.jpg`）：三维度人工评分条形图，可作人工评测证据。

## 关联

应用。它在 LLaDA 之上加了一个外部判据驱动的重掩码控制器，属于把扩散采样器改造成"可编辑生成器"的一类工作，也是综述里说明 LLaDA 能被下游任务直接微调的实例。
