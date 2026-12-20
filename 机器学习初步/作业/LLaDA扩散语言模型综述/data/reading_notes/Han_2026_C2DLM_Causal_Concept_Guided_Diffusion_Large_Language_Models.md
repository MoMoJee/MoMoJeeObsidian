# Han et al. 2026 — C²DLM: Causal Concept-Guided Diffusion Large Language Models

- 目录：`data/mineru/Han_2026_C2DLM_Causal_Concept_Guided_Diffusion_Large_Language_Models`
- 发表处：预印本（文中未标注会议或期刊）
- 机构：浙江大学计算机科学与技术学院、华为诺亚方舟实验室、上海人工智能实验室
- 类型：方法（SFT 阶段的注意力约束）

## 问题

自回归模型受因果掩码限制只能从左到右，扩散语言模型的全连接注意力又完全丢弃因果顺序；两者在需要因果先验的推理任务上都不够。作者想把概念级因果图作为先验注入 DLM 的注意力，而不改变模型结构。

## 方法

先用教师 LLM（GLM-4.5）从 CoT 中抽取概念及其因果关系，得到概念级有向图和监督掩码 $M$：1 表示鼓励，0 表示中性，-1 表示反向或跨步依赖。训练时采用 V-aware Re-attention：把每个头的注意力乘以对应 value 向量的 L2 范数，得到加权注意力 $\tilde A$；对鼓励集与中性集分别求均值，二者比值低于阈值 $\alpha$ 时才产生 ratio loss；对 -1 集合加平方惩罚。总损失为 $\mathcal L_{\mathrm{DLM}}+\gamma/|J|\sum \mathcal L_{\mathrm{row}}$，$\gamma$ 用先升后降的 scheduler 稳定训练。对没有显式因果结构的任务，另加规则式半自回归步监督。

## 数据与规模

主模型 LLaDA-8B-Instruct，LoRA rank 128，学习率 $2\times10^{-5}$，2 张 A100 40GB。COT-OrderPerturb 训练 10 epoch，Sudoku 10 epoch，STG_H 40 epoch。六个下游任务只用 686 条 GLM-4.5 标注的 s1k 样本，训练上下文 1600。总 token 数与算力未报告。

## 主结果

- COT-OrderPerturb 的 Normal COT：50.6% vs 直接 SFT 38.6%，+12.00；训练效率 3.2 倍（表 2、图 4）。
- Sudoku $n=200$：87.89% vs 77.05%（+10.84）；$n=500$ 91.21 vs 90.23；$n=5000$ 92.97 vs 92.14（表 3）。
- STG 四个子集的 IID/OOD 平均 +7.43%；STG_M 的 OOD +12.00，STG_H 的 IID +10.40（表 4）。
- 六个下游任务平均 62.32% vs SFT 61.01%（+1.31），其中 SAT +3.64（表 5）。
- 教师因果图人工抽检 50 例，可解码样本的准确率 93.42%±1.41%；标注成本约 $0.46/百万 token（表 7、附录 D）。

## 作者承认的局限

Limitations 明确写到：只验证 LLaDA-8B-Instruct，受算力与底座限制，性能仍落后 SOTA 自回归模型；更大规模 DLM 未探索；只在 SFT 阶段注入因果知识，预训练阶段基本未研究；真实世界因果图复杂，在更复杂的图或超长 CoT 上抽取并受益仍是难题。

## 可支撑的论点

- 在 LLaDA 的 SFT 阶段注入概念级因果先验，只用 686 条标注样本就取得 +1.31 的平均增益，说明 DLM 的一部分弱项来自注意力先验缺失，而不只是数据规模（表 5）。
- 增益在显式因果任务上更大，且数据越少越明显（Sudoku $n=200$ 为 +10.84），支持“结构先验可替代部分数据”的判断（表 3）。
- 本文认为，COT-OrderPerturb 是合成 DAG 任务，50.6% 不能直接等同于真实数学推理；它的价值在于隔离“顺序敏感性”这一变量（表 2）。

## 可引用图

- 图 1（`images/201528e95cb834f435ad4fdda7d08619dc0f92a7ee96891430d9c1597610de2f.jpg`）：AR、DLM、C²DLM 三者的注意力先验对比。
- 图 2（`images/165c19fe22f1996f1463f87a108c64ed2c52411f41fd69fac7bbfba63d5acc64.jpg`）：因果抽取、V-aware 加权、tokenizer 对齐与损失注入的完整流程。
- 图 6（`images/3daf9b6cf3070d3166751b6000f50c0c4f1c02cd6a686e7b5e1e9013a0025dfa.jpg`）：STG 上的注意力可视化，显示因果因子、虚假相关与无关因子的区分。

## 关联

扩展。它在 LLaDA 的 SFT 上增加因果注意力约束，属于主线上的“结构先验”扩展。
