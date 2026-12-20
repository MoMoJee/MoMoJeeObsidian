# Song et al. 2021 — Score-Based Generative Modeling through Stochastic Differential Equations

- 目录：`data/mineru/Score_Based_Generative_Modeling_through_Stochastic_Differential_Equations`
- 发表处：ICLR 2021
- 机构：斯坦福大学、Google Brain
- 类型：方法（连续时间扩散的理论框架）

## 问题

SMLD 与 DDPM 都依赖固定噪声级数与离散过程，采样器选择少，也不能精确算似然。作者要把它们放进连续时间 SDE，统一训练、采样与条件生成。

## 方法

前向 Itô SDE 为 $d\mathbf{x}=\mathbf{f}(\mathbf{x},t)dt+g(t)d\mathbf{w}$，把数据变成已知先验；反向 SDE 只依赖 score $\nabla_{\mathbf{x}}\log p_t(\mathbf{x})$（式 6）。用时间相关网络做去噪 score matching（式 7）估计该 score。作者给出 VE、VP 与 sub-VP 三种 SDE；三者漂移都是仿射的，转移核为高斯，可闭式计算。采样可用任意 SDE 求解器；另提 predictor-corrector，用数值求解器预测、用 Langevin/HMC 按当前 score 校正，以及概率流 ODE（式 13）。概率流 ODE 共享边缘分布，可精确算似然与潜变量插值。条件生成把 $\nabla_{\mathbf{x}}\log p_t(\mathbf{y}\mid\mathbf{x})$ 加到 score（式 14），不重训即可做类条件、inpainting 与上色。

## 适用条件

状态须连续、噪声为高斯、漂移仿射才能有闭式转移核；系数需全局 Lipschitz；$T$ 要让 $p_T$ 近似先验；score 要在整个 $[0,T]$ 可估。文本 token 离散，不能直接套用式 6、13。

## 数据与规模

CIFAR-10 32×32 无条件生成；LSUN 256×256；CelebA-HQ 1024×1024。模型为 NCSN++/DDPM++ U-Net 变体；参数量、训练 token 与算力未报告。

## 主结果

- CIFAR-10 无条件 FID 2.20、IS 9.89（NCSN++ cont. deep, VE；表 3，PC 采样，取训练中 FID 最小的 checkpoint）。
- 同一框架下 NLL 2.99 bits/dim（DDPM++ cont. deep, sub-VP；表 2，均匀去量化的 CIFAR-10，黑盒 ODE 求解器，最后一个 checkpoint）。
- PC1000 优于 P1000：VE 的 FID 从 4.98 降到 3.62，VP 从 3.24 降到 3.21（表 1，5 次采样均值）。
- 首次用 score-based 模型生成 1024×1024 的 CelebA-HQ 高保真样本（4.4 节）。
- 概率流 ODE 可减少 90% 以上函数评估而视觉质量基本不变（图 3）。

## 作者承认的局限

采样仍比 GAN 慢；采样器超参数多，缺少自动选择方法；不同 sampler 的优劣需更系统研究。

## 可支撑的论点

- 连续扩散的采样质量、精确似然与条件生成可以在同一个 score 框架内统一，这是后续扩散模型的理论底座（表 2、表 3）。
- 本文认为，这套推导不能直接搬到 LLaDA：文本离散，VE/VP 的高斯转移核与 $\nabla\log p_t$ 不成立；掩码扩散只能在连续时间 ELBO 层面类比。

## 可引用图

- 图 1（`images/9bad21dba931b2808e5cbb3f2cee6eea2d6e2f10c19d1b61708d1b9881823fd3.jpg`）：前向加噪与反向 SDE 的一页式示意。
- 图 2（`images/456365fd39fc43595cf0233228437d0400f300a6fc8836f8f960b8e6b66c2144.jpg`）：SDE、概率流 ODE 与 score 估计的关系。
- 图 3（`images/a723b8ac490409ad4022569d971199503ed5567d7280a2994c94a5b729a9703b.jpg`）：自适应步长、NFE 降低与潜变量插值三件事并置。

## 关联

前史。它为理解 LLaDA 的离散吸收扩散提供连续时间的对照框架，但两者的状态空间与噪声核不同。
