# Gushchin et al. 2026 — Alpha Diffusion Language Models: Factorization Alone Is Not the Problem

- 目录：`data/mineru/Gushchin_2026_Alpha_Diffusion_Language_Models_Factorization_Alone_Is_Not_the_Problem`
- 发表处：预印本（文中未标注会议或期刊）
- 机构：Applied AI Institute、AXXX、Yandex Research
- 类型：方法（训练目标与理论分析）

## 问题

并行解码时，各位置独立预测的 token 可能各自合理、组合起来却无效。已有工作多把原因归于因子化去噪器，作者认为分解本身不是根因：标准交叉熵只拟合每个 token 的条件边缘，而并行生成需要一致的联合预测。

## 方法

把 alpha loss（广义交叉熵）作用到整段掩码 token 的联合概率上，而不是逐 token 相加。$\alpha\to0$ 退化为 token 交叉熵，$\alpha=1$ 时最小化期望损失等价于预测联合众数。理论部分区分两种情况：无分解时最优解是低温目标 $q_T$；有分解时最优去噪器拟合一个辅助分布 $\pi_\alpha^*$ 的边缘，该分布在对 $q_T$ 的 KL 与 total correlation 之间折中。Proposition 1 给出 $1/m<\alpha<1$ 时的充分条件：因子化最优解只落在一个合法完成组内，且组内所有完成都保留正概率。实际训练用 $k$ 参数化，$\alpha_{\mathrm{eff}}=k/m$，并对掩码数归一化；从预训练去噪器热启动。采样沿用 confidence 或 ancestral，可接块扩散。

## 数据与规模

TinyGSM 训练、GSM8K 测试；12 层 DiT、768 宽、512 token、batch 512、4 张 GPU，共享 200k 次更新后再续 50k。SDAR-1.7B-Chat 上用 272,872 条数学样本与 OpenCodeInstruct 代码数据微调，4,000 步、batch 128、学习率 $5\times10^{-6}$。参数量与预训练算力未报告。

## 主结果

- 4 NFE：AlphaDLM（$k=16$）GSM8K 34.6%，同采样器的 MDLM（confidence）4.2%，其他 baseline 最高 7.7%（S-FLM top-1）。表 1、图 1。
- 16 NFE：序列级 $k=8$ 49.2%，token-wise 最好 44.4%（表 1、表 3）。
- 单次评估：$k=16$ 6.29%（83/1319），token-wise 最好 2.12%；$k=32$ 时 7.66%，$k=64$ 回落到 6.75%（图 4(c,d)、表 3）。
- 32 NFE ancestral：$k$ 从 1 增到 16，$T=1$ 时 8.2%→32.5%，$T=0$ 时 26.0%→37.1%（表 4、图 5）。
- SDAR-1.7B、阈值 0.99：MATH500 51.5 vs CE 50.6，GSM8K 77.2 vs 76.3，TPF 分别 +31.6%、+27.1%；HumanEval 60.6 持平，TPF 1.74→1.94（图 6）。

## 作者承认的局限

原文没有单列 Limitations，但正文明确写到：单次评估仍低于多步，且不保证找到真实条件众数；Proposition 1 只针对固定上下文下的总体最优，不构成神经网络训练收敛保证；每个配方只用一个种子，报告的是单 checkpoint 的观测比例，无重复训练方差；与 FMLM+/DBTM 的比较未匹配总训练算力。

## 可支撑的论点

- 并行解码的失败不能全归因于分解式架构：只改训练目标，4 NFE 的 GSM8K 就从 4.2% 升到 34.6%（表 1）。
- 收益依赖解码预算，$k=16$ 适合 4 NFE、$k=8$ 适合 16 NFE，目标与采样器需要联合选择（表 3）。
- 本文认为，TinyGSM 只用了 12 层、768 宽的 DiT，34.6% 不能外推为 8B 级 LLaDA 的普遍结论；应与 SDAR-1.7B 上约 +1 个点的增益一起看（图 6）。

## 可引用图

- 图 2（`images/d9ca202379d2c20b44a004d1695a430d129adbb3629b34c9b1f1626160293e89.jpg`）：边缘拟合、token-mode 与 joint-mode 三种最优分布对比，直接说明序列级目标为何能排除无效组合。
- 图 10（`images/b68cb91ed96e5314ca1413bd2ea55616a6f64b67339356b6f91911f1c5a4a54e.jpg`）：$\alpha=0.55$ 时选定一组后仍保留组内多个合法完成，配合 Proposition 1。
- 图 1（`images/2df7ee1bedff2c75de20221d112942ae6a3b24062b778ec69f125ebb0aba9e61.jpg`）：1–16 NFE 的 GSM8K 曲线，说明低预算下的收益。

## 关联

批评。它正面质疑“因子化是并行解码瓶颈”的常见归因，并给出不改架构、只改目标函数的修正；相对 LLaDA 主线属于训练目标方向的扩展。
