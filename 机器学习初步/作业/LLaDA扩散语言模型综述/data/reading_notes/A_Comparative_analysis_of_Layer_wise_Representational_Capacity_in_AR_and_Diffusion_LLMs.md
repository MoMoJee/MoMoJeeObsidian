# Goel et al. 2026 — A Comparative Analysis of Layer-wise Representational Capacity in AR and Diffusion LLMs

- 目录：`data/mineru/A_Comparative_analysis_of_Layer_wise_Representational_Capacity_in_AR_and_Diffusion_LLMs`
- 发表处：arXiv:2603.07475v4（2026-08-02）
- 机构：Qualcomm AI Research, Qualcomm Technologies Inc.
- 类型：评测（表示分析）

## 问题

扩散目标是否真的改变语言模型的内部表示，还是只换了一种解码方式，此前没有层与 token 级别的系统比较。已有工作多关注并行解码、缓存和架构优化，缺少对“扩散训练把信息组织成什么样”的直接证据。

## 方法

对相邻层、相邻 token 的隐状态计算余弦相似度，并跨 prompt 聚合。再把相邻层相似度最高且彼此不相邻的若干层选为可跳过层，推理时令 $h_\ell:=h_{\ell-1}$，用跳层后的准确率检验这些层是否冗余。比较 LLaDA-8B（从零训练的离散扩散）、Qwen2.5-7B（原生 AR）、Dream-7B（由 Qwen2.5 初始化后做扩散训练）。在 GSM8K、MATH-500、HumanEval、MBPP 上测跳 0/2/4/6 层，扩散解码 32 步、上下文 2048。

## 数据与规模

7–8B 模型各一个，不训练，只做推理干预；相似度图分别看 32 与 128 个解码 token。评测用各模型公开推理代码与默认 tokenizer，前缀缓存按 Fast-dLLM 设置。训练算力与数据量未报告。

## 主结果

- LLaDA 第 1–13 层相邻余弦大于 0.95，形成平台，14–31 层才出现细化；Dream-7B 与 Qwen2.5 没有该平台，低相似带从第 2–6 层就出现。图 3，128 token 解码。
- LLaDA 跳 6 层（18.75% FLOPs）在 GSM8K/MATH-500/MBPP 保留 93–97%，HumanEval 83%；跳 8 层（25%）保留 60–94%。表 1、表 3。
- Qwen2.5 跳 2 层保留 77–94%（均值 85%），跳 4 层降到 37–47%（均值 43%），跳 6 层 3–6%；Dream-7B-base 在 2/4/6 层为 78%、50–80%、8–25%；LLaDA 对应为 87–100%、83–97%。表 1。
- 连续跳 8 层会把 LLaDA 的 GSM8K 保留率从 94% 拉到 40%，HumanEval 从 60% 拉到 8%；按本文选层则为 94% 与 60%。表 2。
- 8 层跳层的墙钟时间降幅：GSM8K 10%、MATH-500 29%、HumanEval 27%、MBPP 29%；2 层时 GSM8K 为 -8%、MATH-500 为 -3%。表 4。

## 作者承认的局限

余弦相似度只反映一阶方向稳定性，不刻画表示的信息内容；只覆盖一个原生 dLLM 与一个 AR 初始化 dLLM，SEDD、RL 后训练、多模态未测；缺少同规模从零训练的 AR 对照，只能比 7B 与 8B；表 1 注明 baseline 接近地板时百分比会被采样噪声放大。

## 可支撑的论点

- LLaDA 早层的高相似平台与跳层鲁棒性对应：跳 6 层仍保留 93–97%，而 Qwen2.5 跳 6 层只剩 3–6%（表 1、图 3）。
- Dream-7B 由 Qwen2.5 初始化，层相似与 recency 模式贴近 Qwen2.5，说明初始化留下的表示结构可以压过扩散目标（图 1a、图 3）。本文认为这使“扩散目标天然产生全局表示”需要限定为从零训练的情形。

## 可引用图

- 图 1a（`images/ca7ce8380c485c50a63786df10eef977b71e281c44414e567ddea6966606d8e5.jpg`）：三种模型的层相似曲线，能说明 LLaDA 早层平台与 Dream-7B 的 AR 式剖面。
- 图 3（`images/31970b6113b8355729f56778fda18867874d0e576e409bc90b061b246994c98c.jpg`）：LLaDA 第 1–13 层的 >0.95 平台，是“早层冗余”的核心证据。
- 图 4（`images/affb22f7434a14dbaffdd24dbc15eef211fc3a0a7ace40bfdae4607df132172d.jpg`）：token 级相似度随层变化，用来说明 LLaDA 的 recency bias 只出现在后层。

## 关联

扩展。它直接以 LLaDA 为分析对象，为 LLaDA 的推理加速和“扩散目标改变表示”提供层级证据。
