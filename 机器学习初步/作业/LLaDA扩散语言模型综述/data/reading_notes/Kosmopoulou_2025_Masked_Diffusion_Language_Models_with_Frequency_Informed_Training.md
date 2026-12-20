# Kosmopoulou et al. 2025 — Masked Diffusion Language Models with Frequency-Informed Training

- 目录：`data/mineru/Kosmopoulou_2025_Masked_Diffusion_Language_Models_with_Frequency_Informed_Training`
- 发表处：BabyLM 2025 Challenge（参赛系统报告）
- 机构：雅典国立技术大学、Archimedes RU / Athena RC、伯尔尼大学
- 类型：方法（数据受限条件下的预训练）

## 问题

儿童到 12 岁接触的词不到一亿，而主流语言模型用上万亿 token。BabyLM 2025 严格赛道把预算压到 1 亿词、最多 10 个 epoch。上一届获胜的 GPT-BERT 用 MLM 加下一词预测的混合目标，但 MLM 每个 epoch 只用到 15% 的 token，自回归又受因果注意力限制。掩码扩散在不同掩码率上学习，理论上样本效率更高，但数据稀缺时是否成立尚未验证；作者担心多步去噪反而放大过拟合。

## 方法

架构沿用 LTG-BERT 并加注意力门控，再引入 timestep embedding 与 AdaLN，让模型知道当前掩码水平。训练目标是 MDLM 的简化连续时间 NELBO（式 1）：只在掩码位置算交叉熵，再按 $\alpha_t'/(1-\alpha_t)$ 对不同掩码率加权。作者系统比较 uniform、cosine、单峰与双峰高斯噪声日程，并发现高斯日程下必须把 $\alpha_t'$ 的幂次 $\gamma$ 调小甚至去掉，否则零样本表现会垮。频率知情掩码是主要改动：按全局词频排名，min-max 归一化后取 $p<1$ 次幂软化，再条件缩放使每句掩码概率均值等于目标 $1-\alpha_t$（式 2）；训练中把 $p$ 从 0 线性升到 0.02，形成由常用词转向稀有词的课程。

## 数据与规模

BabyLM 2025 strict 的 1 亿词语料，训练 10 个 epoch。提交模型 126.6M 参数，BPE 词表 16384，序列长 512，batch 512，共 7530 步；消融实验用序列长 128。评测走 BabyLM 官方流程：BLiMP、BLiMP Supplement、EWoK、COMPS、Entity Tracking 零样本，GLUE／SuperGLUE 微调，以及 Reading、AoA、WUG 等人类对齐指标。

## 主结果

- 表 1（5 个随机种子，无时间条件）：cosine 比 uniform 好，BLiMP 79.05 对 77.91，BLiMP Sup. 70.74 对 67.63，EWoK 52.44 对 51.98；cosine 平均掩码率 0.36，uniform 为 0.5。
- 表 2（单种子）：双峰日程在 $\gamma=0.1$ 时 BLiMP 79.49、Sup. 72.81，而 $\gamma=1.0$ 只有 68.13、63.0，说明导数项不缩放会明显伤害零样本。
- 表 3（5 个种子）：频率加权把 BLiMP Sup. 从 70.74 提到 71.77，其余接近持平；带时间条件的评测下，形容词名物化测试在配对比较中平均 +7.5 点，但该测试跨种子方差大。
- 表 4–6（对比最佳基线 GPT-BERT 混合模型）：提交模型 BLiMP 76.9 对 80.5、EWoK 51.8 对 52.4、COMPS 56.4 对 59.7，但 Entity Tracking 40.8 对 39.9；微调侧 MRPC 88.7 对 85.8、RTE 64.7 对 59.0；人类对齐侧 Reading 7.4 对 6.3、WUG 形容词 49.6 对 41.2，而 WUG 过去时 15.4 对 27.1、AoA −22.0 对 22.3。

## 作者承认的局限

工作是把 MDLM 接进 LTG-BERT 的概念性整合，架构改动很小；MDLM 常见的其他优化没有探索；用传统扩散方式对短句做低方差、高效率的似然估计仍是开放问题，作者怀疑当前基于 MLM 的打分虽能反映相对趋势，但可能低估了模型。

## 可支撑的论点

- 在 1 亿词、10 epoch 的预算内，掩码扩散预训练可以和 GPT-BERT 式混合基线互有胜负（表 4–6），说明扩散目标并非只在大数据下成立。
- 噪声日程与 NELBO 权重是这套目标里的一等变量：同为高斯日程，单峰在 $\gamma=1.0$ 时 BLiMP 只有 55.70，双峰在 $\gamma=0.1$ 时到 79.49（表 2），引用“扩散在小数据上可行”时必须带日程条件。
- 本文认为，表 6 里 WUG 过去时与 AoA 的明显退步说明该模型在形态泛化与人类习得顺序上并不均衡，不能只用 Reading 与形容词名物化两项支持“更像人类”。

## 可引用图

原文只有表 1–6，图片目录中的 8 个文件未在正文引用，也没有图注，因此没有可引用的机制图。

## 关联

扩展。它把 LLaDA 所属的掩码扩散范式移到“小模型、小语料、长训练”的另一端，用 BabyLM 的评测口径检验同一目标的样本效率，是主线的规模下界参照。
