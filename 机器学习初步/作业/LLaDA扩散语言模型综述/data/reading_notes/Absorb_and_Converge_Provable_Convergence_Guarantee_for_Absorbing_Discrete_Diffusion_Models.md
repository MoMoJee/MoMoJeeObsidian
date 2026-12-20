# Liang et al.（年份未标注）— Absorb and Converge: Provable Convergence Guarantee for Absorbing Discrete Diffusion Models

- 目录：`data/mineru/Absorb_and_Converge_Provable_Convergence_Guarantee_for_Absorbing_Discrete_Diffusion_Models`
- 发表处：arXiv 预印本（原文未标注年份与会议）
- 机构：俄亥俄州立大学、加州大学戴维斯分校
- 类型：理论

## 问题

离散扩散的生成质量对速率矩阵敏感，absorbing rate 在困惑度和 NLL 上长期优于 uniform rate，但已有的有限时间误差界几乎都针对 uniform 或对称速率矩阵。absorbing 链的平稳分布是单点 [MASK]，直接用它初始化会让 KL 散度出现 $\log 0$。作者要补上这一情形下 $\tau$-leaping 与 uniformization 的收敛保证。

## 方法

前向链用 absorbing 速率矩阵 $Q^{tok}=\mathbf{1}_S e_{[\mathrm{MASK}]}^{\intercal}-I_S$。每个非 mask token 以 $1-e^{-t}$ 的概率进入 [MASK]，进入后不再离开（Proposition 1）。为绕开单点平稳分布，初始化用 $p_{init}$，把 $\epsilon_T=e^{-T}$ 的质量均分给非 mask 状态（式 3）。训练仍用 score entropy（式 2），分析分别覆盖 $\tau$-leaping 与 uniformization。技术点有三处：用 Jensen 分解 KL 代替 log-Sobolev 不等式；只在 $Q(y,x)>0$ 的区域给 score 上界，得到 $t^{-1}$ 衰减；在 Assumption 4（数据中 [MASK] 的相对似然有下界 $\gamma$）下给出不依赖早停的界。

## 数据与规模

纯理论，无实验、无参数规模与算力报告。对象是 $d$ 维、词表大小 $S$ 的序列空间 $[S]^d$；结论以 $d$、$\varepsilon$、$\delta$、$\gamma$ 表示。

## 主结果

- $\tau$-leaping 达到 $\varepsilon$ 的 KL 误差需 $\widetilde{\mathcal{O}}(d/\varepsilon)$ 步，uniform rate 的对照为 $\widetilde{\mathcal{O}}(d^2/\varepsilon)$；表 1，同一采样器与 $[S]^d$ 空间，absorbing 对 $d$ 的依赖从二次降到一次。
- uniformization 的期望步数为 $\mathcal{O}(d(\log\log(d/\varepsilon)+\log\delta^{-1}))$，uniform rate 为 $\mathcal{O}(d(\log(d/\varepsilon)+\log\delta^{-1}))$；表 1。
- 去掉早停后，$\tau$-leaping 需 $\widetilde{\mathcal{O}}(d\gamma^{-1}/\varepsilon)$ 步（Theorem 4），uniformization 为 $\mathcal{O}(d(\log\log(d/\varepsilon)+\gamma^{-1}))$（Theorem 5）；$\gamma$ 越大步数越少。
- 初始化误差 $\mathrm{KL}(q_T\|p_{init})\lesssim d e^{-T}$（Theorem 1），取 $T=\log(d/\varepsilon)$ 即可控制。

## 作者承认的局限

未单列 Limitations。结论只把条件生成的收敛保证列为未来方向。定理依赖 score 估计误差有界（Assumption 1、3）、$\log\hat{s}$ 有界（Assumption 2）、初始 mask 数 $m(x_0)\le m_0$（Theorem 2、4）等条件。

## 可支撑的论点

- absorbing 速率在理论上可用更少的步数达到同样的 KL 精度，表 1 的 $d$ 依赖与已有的经验观察一致。
- 本文认为，这些界假设了 score 预言机与有界估计，不能直接当作 LLaDA 实际采样步数的预测；引用时应把它放在“解释 absorbing 优势”的理论位置。

## 可引用图

原文没有机制图；`images/` 下 115 个 jpg 均为公式或符号切图，无法作为综述插图。

## 关联

前史。它为 LLaDA 所采用的 absorbing mask 提供有限时间收敛界，是理解该路线可行性的理论依据。
