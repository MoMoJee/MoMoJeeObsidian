# Frkovic et al. 2026 — Re-evaluating Confidence Remasking in Masked Diffusion Language Models

- 目录：`data/mineru/Frkovic_2026_Re_evaluating_Confidence_Remasking_in_Masked_Diffusion_Language_Models`
- 发表处：arXiv 2606.12232（预印本，原文未标注会议）
- 机构：University of Amsterdam（UvA-Bosch Delta Lab）、Bosch Center for AI、University of Basel、Johns Hopkins University
- 类型：评测/批评（免训练重掩码方法的再评估）

## 问题

掩码扩散一旦解掩码就不能改，早期错误会一直留着。WINO 用“影子 token”估留一置信度，把不可信的已解位置重掩。但原文基线是最高置信度采样，没和 Fast-dLLM 的阈值解掩码比；评测又集中在大块长（$BL\ge128$）与贪心解码，无法判断收益来自重掩码还是自适应解掩码。

## 方法

本文不提出新算法，而是重做评测。用 LLaDA-8B-Instruct 与 Dream-v0-Instruct-7B，四个基准 GSM8K、MATH-500、HumanEval、MBPP，扫 $\lambda_1\in\{0.5,\dots,0.9\}$ 画准确率-NFE 前沿，比较 Fast-dLLM 与 WINO（$\lambda_2=0.8$），块长取 32 与 128。再补三类实验：用真正的留一预测作 oracle 上界；统计 flip-flop 率（重掩后又预测回同一词的比例）；把解码扩展到 $\tau=0.8/1.5$ 的非贪心采样与 dUltra 的 Bernoulli 随机解掩码。

## 数据与规模

模型为 8B（LLaDA）与 7B（Dream），评测集为上述四个 benchmark。本文只做推理评测，训练数据与算力未报告。

## 主结果

- $BL=32$、贪心：WINO 相对 Fast-dLLM 最优点的平均提升仅 0.4%（LLaDA）与 0.5%（Dream）；$BL=128$ 为 1.3% 与 1.5%，但 WINO@128 仍低于 Fast-dLLM@32。图 1。
- 影子置信度与 oracle 留一置信度的 top-1 一致率接近 100%（附录图 9 为 >97%），oracle 却需约 14 倍 NFE；直接用原位置置信度则无收益。图 2。
- flip-flop 率：LLaDA 75–90%、Dream 85–95% 的重掩位置最后又还原成原 token。图 3。
- 非贪心 $\tau=0.8$：pass@1 平均提升约 2.6%，到 pass@64 只剩约 0.7%；$\tau=1.5$ 降为 1.6% 与 0.3%。图 4。
- 接在 dUltra 的随机解掩码上，WINO 平均提分 3.2%，只多 2 个 NFE。图 5。

## 作者承认的局限

Limitations 写明：只深入评估 WINO 这一个代表方法，ReMDM、Saber、COVER 是否同样结论需按同一框架检验（附录图 8 显示 Saber 在 $BL=32$ 同样无效）；重掩码对多样性的负面影响是否也出现在需重训练的方法上，尚未验证。

## 可支撑的论点

- 免训练重掩码在常用短块长下几乎没有净收益，加上影子块延迟后更不划算；此前提升主要来自修补大块长下 Fast-dLLM 的退化（图 1）。
- 限制自纠错效果的不是“找不准该重掩的位置”，而是模型提不出更好的词，flip-flop 率 75–95% 直接说明这一点（图 3）。
- 本文认为，这篇是综述必备的反证：它把“扩散可自我纠错”从机制承诺降级为依赖解码设置的工程效果。

## 可引用图

- 图 1（`images/89e05cbfcee7050c056bff8f74f7bbbcde7f09615a2cc6e4866b7090b8e3a653.jpg`）：两种块长下 WINO 与 Fast-dLLM 的准确率-NFE 前沿。
- 图 3（`images/70ab126a48a62b555c5c56c3786d44d1800c1543654f151b966a4b938ac2ed7f.jpg`）：flip-flop 频率沿前沿的分布。
- 图 4（`images/c94171a85a34f8810b9c3a1bfe095e55f8f12415d0213fd3b1185722ef4ef85e.jpg`）：pass@k 随 k 增大优势消失，说明重掩码加剧多样性塌缩。

## 关联

批评。直接针对 WINO 与 Fast-dLLM 这条 LLaDA 加速/自纠错路线，与“置信度重掩码有效”的同期结论形成对照，给综述的“边界”一节提供负面的硬证据。
