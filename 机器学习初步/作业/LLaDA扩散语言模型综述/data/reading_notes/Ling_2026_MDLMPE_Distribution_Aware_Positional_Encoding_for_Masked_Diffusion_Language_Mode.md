# Ling et al. 2026 — MDLMPE: Distribution Aware Positional Encoding for Masked Diffusion Language Models

- 目录：`data/mineru/Ling_2026_MDLMPE_Distribution_Aware_Positional_Encoding_for_Masked_Diffusion_Language_Mode`
- 发表处：未标注（双栏会议格式，含 Supplementary Material）
- 机构：中国科学院大学、HUJING 数字媒体集团、南京大学计算机软件新技术国家重点实验室、复旦大学
- 类型：方法（掩码扩散语言模型的位置编码）

## 问题

自回归解码暴露的是一段连续前缀，掩码扩散（MDLM）每一步揭开的是不连续、不断变化的已揭示/被掩码集合。RoPE 只编码"两个位置相隔几步"，同一对索引在完全不同的可见性结构下会得到相同相位；而 MDLM 中某个 token 的预测不只看它在哪，还要看周围有多少、多远的可用证据。已有的 LongLLaDA、UltraLLaDA 改 RoPE 是为了外推到更长上下文，没有处理当前去噪步内可见性分布的问题。

## 方法

把可见性写成与内容无关的二值序列 $b_t=\mathbb{I}[x_t\neq x_{\text{mask}}]a_t$（式 1）。对目标位置 $i$ 用截断高斯核加权（$W/L=3/16$，$\sigma=W/4$，式 2），再用与 RoPE 同频的移位正弦基 $c_{t,f}=\frac12[1+\sin(t\omega_f)]$ 做加权聚合，得到比值 $r_{i,f}=u_{i,f}/d_{i,f}\in[0,1]$（式 3），低频概括整体密度、高频区分局部拓扑。表示分两路使用：token 侧 $z_i=W_pu_i+b_p$ 经有界门控（$\gamma\le0.1$，初值 0.01）加到词嵌入上；注意力对侧先把一对 token 的特征对称平均（式 4），经 $\arccos$ 映射和共享 MLP 产生有界相位残差 $|\delta_{ij,f}|\le\tau_{\max}=0.25$（式 5–6），只作用在一半旋转频率上，另一半保留原 RoPE（式 7–8）。相位 MLP 末层零初始化，训练起点严格等于 RoPE；SFT 时 MDLMPE 头从 10% 到 90% 训练进度线性启用。可见性向量在训练与推理都只由当前输入重算，不含干净答案。

## 数据与规模

LLaDA-8B 与 DREAM-7B 在 Tulu-3、SmolTalk 上做 SFT；另从零预训练配对的 100M 模型（hidden 768、12 层、12 头、4 个 KV 头、词表 126,464，OWT 200K 步、序列 1024）。全部实验用 8×A100 80GB。总训练 token 与 GPU 小时未报告。

## 主结果

- LLaDA-8B Tulu SFT：HellaSwag 68.6→71.4，GSM8K 67.4→70.1，ARC-C 60.7→63.2，HumanEval 42.3→44.6；MATH 30.2→29.3，MBPP 40.7→40.3。表 1。
- DREAM-7B Tulu SFT：MATH 35.5→36.4，HumanEval 50.4→52.8，MMLU 62.2→63.8；GSM8K 71.2→70.8。表 1。
- 100M 从零预训练：LLaDA 的 1BW 239.34→229.80、Text8 214.31→203.65、OWT 27.08→26.13，但 PTB 144.55→170.18；DREAM 的 PTB 97.05→81.24、WT2 63.74→58.82。表 2。
- 块扩散：DREAM 块大小 32 时 HellaSwag 65.1→67.7；块大小 64 时 MMLU 60.9→62.0；LLaDA 块大小 64 时 MMLU 59.6→60.3、ARC 60.0→60.9。表 3。
- 组件消融（LLaDA-7B、Tulu 50K 训练 / 2K 测试）：RoPE 3.159 / 17.24，仅二值 3.193 / 17.67，加高斯 3.154 / 16.88，双路齐全 3.131 / 16.13。表 4。

## 作者承认的局限

未单列 Limitations。§A.3 明确写两条：与 RoPE 同频可能让残差与原相位相关；固定基不如完全学习的坐标映射灵活，只靠保留的 RoPE 频率、有界残差和共享 MLP 约束。结论把"更大 MDLM 上的预训练效果与可扩展性、更有效的分布建模与注入方式、跨架构泛化"列为待做工作。

## 可支撑的论点

- 位置编码在 MDLM 里不只是坐标：把"哪些位置已揭示"作为显式信号，能在不改动骨干、调度和输出头的情况下带来一致的任务增益（表 1、表 3）。
- 本文认为，增益幅度多在 1–3 个点、且表 2 有反例（LLaDA 的 PTB 差 25.6），说明该信号对语料与分词较敏感；引用时宜以"多数任务小幅提升"表述，不宜写成普遍有效。

## 可引用图

- 图 1（`images/c12357a27d46539c94a1b61bfa59499ee499f2c142dd92e9ab8d26da3b3b2bf4.jpg`）：自回归连续前缀与 MDLM 非连续揭示的对照，适合综述里解释"同一索引、不同可用上下文"。
- 图 3（`images/809426c41c7a285d45fb5db462bd2cb68bb5c4dca4f3b85b512df9e44d8867e6.jpg`）：单点高斯基与注意力对级分布，说明两路特征的来源。
- 图 5（`images/55a771476d938352881e0426e363050270f2f04d68f345291ccee929991ca1e1.jpg`）：双路注入的整体结构，可配"一半频率保留 RoPE"的说明。

## 关联

扩展。它直接在 LLaDA / DREAM 的现有 checkpoint 上加位置信号，属于围绕 LLaDA 骨干的架构级改进，也回应了"双向注意力如何利用可变上下文"这个问题。
