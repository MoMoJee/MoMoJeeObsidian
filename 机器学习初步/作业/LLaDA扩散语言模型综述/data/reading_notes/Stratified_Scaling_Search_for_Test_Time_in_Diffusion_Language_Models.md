# Bilal et al. 2026 — S3: Stratified Scaling Search for Test-Time in Diffusion Language Models

- 目录：`data/mineru/Stratified_Scaling_Search_for_Test_Time_in_Diffusion_Language_Models`
- 发表处：COLM 2026 投稿版（正文声明遵循 COLM 政策）
- 机构：俄克拉荷马大学、斯坦福大学、Zoox、哥廷根大学、Meta
- 类型：方法（测试时搜索）

## 问题

DLM 的测试时扩展通常只做 best-of-$K$：从同一个基础分布 $p_0$ 独立采 $K$ 条再挑最好的。作者把这件事形式化：$\mathbb E[\max_k f(x_k)]\le \mathcal Q(p_0)+\sigma\sqrt{2\ln K}$，收益只随 $K$ 对数增长；根因是 $p_0$ 的高概率区与 verifier 打分区错位（图 1a–1c）。而 DLM 解码本来就是 $T$ 步随机链，每一步都存在多条可能轨迹，这部分结构此前没被用上。

## 方法

把解码写成路径测度 $p(x_{0:T})=p_T(x_T)\prod_t p_\theta(x_{t-1}\mid x_t,e)$（式 2）。在 KL 约束下最大化期望打分，最优终端分布是 Gibbs 倾斜 $\tilde p_0\propto p_0e^{\tau f}$（式 1、命题 1）。精确地从 $\tilde p_0$ 采样需要 Doob $h$-变换，核为 $p_\theta\cdot h_{t-1}(x_{t-1})/h_t(x_t)$（式 5），其中 $h_t=\mathbb E[e^{\tau f(x_0)}\mid x_t]$ 不可解。$S^3$ 用模型自身的一步干净预测 $\hat x_0$ 过 verifier 的分数 $s$ 作代理，权重 $\tilde w=\exp(\lambda s)$（式 6–8），每步把 $N$ 个粒子各扩成 $b$ 个子代、打分、用 Srinivasan 采样过程（SSP）依权重重采样回 $N$ 个，保留随机性以避免 top-k 剪枝造成的模式塌缩；$T$ 步后对 $N$ 个终态做多数投票，平票时取基础模型 NLL 最低者。verifier 无标签、无需 LLM 当裁判，由结构完整、算术自洽、答案可达、模型置信、非退化五项加权，再加任务约束项。

## 数据与规模

LLaDA-8B-Instruct，生成长度 128，扩散步数 64，block 64；默认 $N=4$、$b=2$、$\lambda=1.0$。评测：GSM8K 1319 题、MATH-500 500 题、TruthfulQA 817 题、ARC-Challenge 1172 题，沿用 Lee et al. 2025 的预处理与答案规范化。每个去噪步约 $TNb$ 次前向与打分。

## 主结果

- 表 1（$N=4,b=2$，block 64）：MATH-500 25.60→30.20（BoK 28.20）；GSM8K 68.16→70.21（BoK 69.56）；TruthfulQA 46.49→49.57（BoK 49.36）；ARC-C 76.11→77.86（BoK 79.30，唯一落后项）。
- 消融（表 2，$K=Nb=8$）：MATH-500 上只做 look-ahead 26.20、只做 tilting 26.40，二者合用 30.20，说明两个部件单独都不够。
- 算力前沿（图 3）：在 MATH-500、GSM8K、TruthfulQA 上同 NFE 下越过 BoK 的 Pareto 前沿；ARC-C 只在低预算时占优。
- block 长度（图 4）：ARC-C 在 block 2/4/16 优于 BoK，8/32/64 落后；MATH-500 与 GSM8K 在所有 block 下都优于两个基线。
- 时延（表 4，MATH，$K=8$）：baseline 总时延 1530.82 秒，$S^3$ 为 12412.98 秒，约 8 倍。

## 作者承认的局限

结论明确两条：依赖 verifier 质量与中间干净预测的准确度，信号噪声大或与目标错位时会把轨迹带偏；粒子扩展与重复打分带来额外算力，需权衡。附录 C 逐项列出 verifier 组件的弱点：关键词匹配纯词法、公式解析不处理复合括号与多行公式、答案可达只查数值出现而非推导、模型置信不等于正确、短输出绕过重复检测。作者还说明式中的权重是"verifier 引导的近似倾斜"，不是对 $\tilde p$ 的无偏粒子滤波（Remark 2）。

## 可支撑的论点

- DLM 的测试时算力应花在去噪轨迹的重分配上，而不只是终端采样数；在同等前向次数下 $S^3$ 越过 BoK 前沿（图 3、表 2）。
- 收益集中在多步数学推理（MATH-500 +4.60 点），在选择题上不稳定（ARC-C 落后 BoK 1.44 点），说明 verifier 的判别力决定方法上限（表 1、图 4）。
- 本文认为，8 倍算力换 4.6 个点属于"可用但昂贵"，且这是无标签 verifier 的结果；若换成有监督 verifier，涨幅与结论都可能改变，不能直接外推为 LLaDA 的通用推理增强。

## 可引用图

- 图 2（`images/74633ee49c1f8742427a8fdfefe095b0cd4ba3937457a37ffb9f371cfeb7060c.jpg`）：$S^3$ 的三段流程（初始化 $N$ 个粒子、扩展并打分、SSP 重采样），是全文机制的骨架图。
- 图 1（`images/482e8df34ef5e51408d701c3521740bc62859dac4eecaf41494f644ecf84ddb5.jpg`、`images/35d43a96be8c069fa7c890481fe9577d9c448c1ce9b89ffc27ab7e9b7cbadf0a.jpg`）：基础分布与 $S^3$ 轨迹搜索的对照，配合 verifier 地形图可说明"密度—质量错位"。
- 图 5a（`images/123bd0b6cf73203b4b392516d58f65fbdda0e5adf1710fbcfe4fbc860dd1ea0f.jpg`）：verifier 分数分布随去噪步右移的 KDE，支撑"重采样确实在向高奖励区移动"。

## 关联

扩展。它在 LLaDA-8B-Instruct 上做免训练推理期搜索，与 d1（RL 微调）、Prism（分层搜索）属同一条"推理能力"支线，区别是不改权重、只改采样。
