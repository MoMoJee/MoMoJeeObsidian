# Haxholli et al. 2025 — Efficient Perplexity Bound and Ratio Matching in Discrete Diffusion Language Models

- 目录：`data/mineru/Haxholli_2025_Efficient_Perplexity_Bound_and_Ratio_Matching_in_Discrete_Diffusion_Language`
- 发表处：预印本（文中未标注会议或期刊）
- 机构：MetaDialog Research
- 类型：方法（含理论：离散扩散的似然界与训练目标）

## 问题

离散扩散的困惑度不容易算，Lou et al. 提出的界又没有紧致性保证。SEDD 直接学习条件概率比，但模型中真正未知的只是每个 token 的边缘，直接学 ratio 既浪费容量，也在 roulette 这类“解掩后仍可修正”的过程上遇到很大的数值尺度差异。

## 方法

在连续时间马尔可夫链框架下给出三个关于 KL 与交叉熵的定理。Theorem 4 得到不依赖函数 $K(a)$ 的交叉熵上界 $J_2$；Proposition 6 把 $J_2$ 中的两个积分项解析化。提出 roulette 转移率矩阵，它是 absorb 与 uniform 的插值，并给出矩阵指数，使未掩码 token 在反向过程中仍可被修正。训练改用 CEDD：用去噪交叉熵 $L_{ll}$ 学 $f_\theta^i(x_t,t)[h]=p_{0|t}^i(h|x_t)$，再用已知的条件 ratio 重构 score。对 uniform 与 roulette 在低 $t$ 的区间做 $\sigma$ 重标定，避免模型过早自信。

## 数据与规模

OpenWebText；GPT-2 small 配置（12 层、12 头、768 维，作者称比标准 Transformer 多约 5% 参数），词表 50,257，batch 512，400k 次更新。$L=128$ 用 1 张 H100，$L=1024$ 用 8 张 H100。具体参数量未报告。评测用 LAMBADA、WikiText2/103、PTB、1BW，生成困惑度由 GPT-2 large 打分。

## 主结果

- $L=128$、1024 反向步：CEDD* absorb 的 GenPerp 143.86，SEDDs 166.35；WikiText2 65.04 vs 69.37，LAMBADA 64.60 vs 67.05，PTB 192.99 vs 208.69，1BW 79.81 vs 83.87（表 1）。
- $L=1024$：CEDD* GenPerp 101.83 vs SEDDs 105.27；但 GPT-2 的 41.02 仍明显更好（表 2）。
- $J_2$ 比 $J_1$ 略紧：CEDD* absorb、$L=1024$ 时 WikiText2 41.18 vs 41.57，LAMBADA 52.10 vs 52.70（表 3）。
- 训练每步约快 15%，生成约快 2%（第 4.2 节）。
- 字符级拼写纠错：CEDD* roulette 在 PAP 89.7、CAP 90.3，SEDD roulette 为 85.1、85.8（表 4）。

## 作者承认的局限

原文没有单列 Limitations；Future Outlook 明确写到：时变 $p_m$ 的 eroulette 只给出形式，未系统实验；噪声 schedule 未系统探索；交叉熵的时间权重是启发式选取，尚无最优权重；离散扩散的 scaling law 与下游实用性仍待研究。

## 可支撑的论点

- 相同网络与数据下，用去噪交叉熵替代 score-entropy，可把 $L=128$ 的生成困惑度从 166.35 降到 143.86，说明“先学边缘再重构 ratio”比直接学 ratio 更省建模容量（表 1）。
- $J_2$ 在所有测试集上都低于 $J_1$，为离散扩散提供了一个更紧、可计算的困惑度上界（表 3）。
- 本文认为，这些实验仍在 GPT-2 small 规模，143.86 的生成困惑度不能与 LLaDA 的 8B 语言建模质量直接比较；其价值在目标函数与评测界，而非规模结论。

## 可引用图

- 图 4（`images/3443cde9832834979ce3d29b8e46084ad0b4a1e1e85855650439255968208d32.jpg`）：absorb 扩散下条件 ratio 的两种情形，说明为何交叉熵只需在掩码位置计算。
- 图 1（`images/c5802e742b28dbfdfc7758e615bc302733140af53d9ad5bdb1dd931eda0b617e.jpg`）：生成困惑度随采样步数的 scaling，比较 SEDDs 与 CEDD*。
- 图 3（`images/e7df4f3748a22eb01debf38b0233f4a2c60991f31a6a7ca004e44d4483dd05ec.jpg`）：$J_1$ 与 $J_2$ 上界在不同测试集上的变化。

## 关联

前史（理论支线）。它属于 SEDD/CTMC 路线的似然与训练目标研究，为后来 LLaDA 式掩码扩散的交叉熵训练提供理论背景，但本身没有训练大规模语言模型。
