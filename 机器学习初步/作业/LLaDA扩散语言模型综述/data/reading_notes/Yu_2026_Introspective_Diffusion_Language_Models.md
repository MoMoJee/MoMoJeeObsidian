# Yu et al. 2026 — Introspective Diffusion Language Models

- 目录：`data/mineru/Yu_2026_Introspective_Diffusion_Language_Models`
- 发表处：arXiv 预印本（正文未标注会议）
- 机构：Together AI、UIUC、UT Austin、Princeton、Stanford
- 类型：方法 + 推理系统

## 问题

扩散语言模型能并行出词，质量却始终落后自回归模型。作者把差距归到“内省一致性”：AR 因为因果掩码加 logit shift，训练时就被要求认可自己刚生成的 token；DLM 走多步双向去噪，生成分布 $q$ 与“回头再看”时的因果分布 $p$ 不一致。第二个缺口在系统层：DLM 的多查询、多步去噪模式与现有 AR 服务栈不兼容，理论并行度换不来吞吐。

## 方法

先定义内省接受率 $\alpha=\frac{1}{L}\sum_k \min(1,p_k(x_k)/q_k(x_k))$：把已生成序列全部可见再做一次前向，得到因果分布 $p_k$，与当初采样用的 $q_k$ 比较。AR 天然 $p=q$，故 $\alpha=1$；实测 SDAR 只有 0.699，LLaDA 2.0-flash 只有 0.568（图 2a，IFEval）。I-DLM 把预训练 AR 转成 DLM：严格因果注意力、logit shift（位置 $i$ 预测 $i+1$）、输入拼成 [全掩码 | 干净序列]，两个区域共用移位交叉熵（式 1），再用 $\hat s=\mathcal L_{\text{mask}}/\mathcal L_{\text{clean}}$ 自动配平两路损失（式 2）。解码用 ISD（算法 1）：一次前向既提交新 token，又用 $p/q$ 接受准则校验上一批 token；拒绝则从 $\mathrm{normalize}(\max(0,p-q))$ 重采样并截断后续，全接受时多采一个 bonus token。步长随接受率自适应，门控 LoRA 只在 mask 位置生效，可切换成逐位无损模式。

## 数据与规模

I-DLM-8B 与 I-DLM-32B 分别由 Qwen3-8B、Qwen3-32B 转换，训练 4.5B token，8 张 H100；无损版另训 rank 128 的 LoRA。评测 15 个基准，全部开 thinking 模式。

## 主结果

- 表 1：I-DLM-8B 的 AIME-24 为 69.6，LLaDA-2.1-mini（16B）为 43.3，差 26.3；AIME-25 为 60.8；MATH-500 96.8，高于 Qwen3-8B 的 95.8；MMLU 82.4，略低于 83.5。LiveCodeBench-v6 比 LLaDA-2.1-mini 高 15.3。
- 表 1/表 2：ARC-C 95.8、GSM8K 95.0、HumanEval 93.3、MBPP 92.2、IFEval 84.7；对应 Qwen3-8B 为 95.8、96.0、95.1、93.4、84.7，差距在 1 分上下（HumanEval 差 1.8）。
- 表 3：stride $N=4$ 时 TPF 2.96、单请求 324.5 tok/s，MATH-500 96.8、MBPP 92.2；$N=8$ 时 TPF 4.01，但 MBPP 降到 88.3。
- 图 5：并发 $C=16$–$32$ 时吞吐是 LLaDA-2.1-mini 的 2.2–3.8 倍、SDAR 的 3.7–4.5 倍；$C=64$ 时单请求约 125 tok/s。
- 图 6a：去掉因果注意力与 logit shift、退回块扩散后，HumanEval 92.7→60.3、MathBench 89.1→71.6，MMLU 只从 82.4 降到 80.0。

## 作者承认的局限

未单列 Limitations。附录 H 给出训练成本与硬件；正文说明 stride 扩到 8 需要继续训练，放松接受阈值 $\tau$ 会牺牲无损保证（表 4：$\tau=1$ 时 HumanEval 93.3→91.2）。

## 可支撑的论点

- 质量差距可以定位为“生成—内省不一致”，而不是并行解码本身；补上一致性后 8B DLM 能追平同源 AR（图 2a、图 6a、表 1）。
- 保留因果结构让 DLM 直接复用 AR 服务栈，吞吐随并发增长而不是平台化（图 2c、§4.2）。
- 本文认为 $\alpha$ 只是相关性诊断，不能证明它单独导致推理能力差异；且基线数字多取自各论文，评测条件并不统一。

## 可引用图

- 图 1（`images/567c18f29ebc8b0fcc85b71d62e70c39c101b98937c8f10ee3a1c24d6301fb80.jpg`、`images/8f627fd40f5bf0f53abfc4cee1dd004d2a2655e4e2993eb486c18503df5c6b9d.jpg`）：左侧画生成分布与内省分布的偏离，右侧给质量—吞吐位置，适合说明问题定义。
- 图 4（`images/c0adf8a733b1e31d4f3c9b33faeb6aa12c6db5542d386b624f6472667661763e.jpg`）：块扩散、投机解码、ISD 三种解码范式的对照，能说明“同一次前向同时生成与校验”。

## 关联

扩展兼批评。它把“越来越像 AR”这条隐含路线说成显式方案，与 LLaDA 2.1 的 token 编辑同期；其结论与 Zhong 2026 的并行度上限批评正面冲突，适合在综述里作为一对张力引用。
