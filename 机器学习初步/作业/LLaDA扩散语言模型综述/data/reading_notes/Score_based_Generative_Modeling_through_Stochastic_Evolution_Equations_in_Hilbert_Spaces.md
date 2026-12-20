# Lim et al. 2023 — Score-based Generative Modeling through Stochastic Evolution Equations in Hilbert Spaces

- 目录：`data/mineru/Score_based_Generative_Modeling_through_Stochastic_Evolution_Equations_in_Hilbert_Spaces`
- 发表处：NeurIPS 2023
- 机构：高丽大学、UNIST、中央大学、LG AI Research
- 类型：方法（Hilbert 空间扩散的理论框架）

## 问题

原连续时间 score 框架写在欧氏空间，覆盖不了函数数据生成，也覆盖不了用图像变换（模糊、像素化、热耗散）代替漂移项的扩散；已有 Hilbert 空间扩散多限常系数或离散时间，缺时变算子的时间反演公式。

## 方法

在可分 Hilbert 空间 $\mathcal{H}$ 上写随机演化方程 $d\mathbf{X}_t=\mathbf{B}_t(\mathbf{X}_t)dt+\mathbf{G}_t d\mathbf{W}_t$，$\mathbf{W}$ 是 $\mathcal{H}$ 值 Wiener 过程，协方差算子要求迹类。无限维无密度，作者用 Fomin 对数导数定义 score 算子 $\mathbf{S}_\lambda=\mathbf{G}_t\mathbf{G}_t^*\rho$（式 13），替代 $\nabla\log p$。再用 Kolmogorov 方程证明时变时间反演公式（定理 2.1）：反向漂移为 $-\mathbf{B}_{T-t}+\mathbf{S}_\lambda(T-t,\cdot)$。据此提出 HDM-SDE（Fourier neural operator，生成函数与运动）与 HDM-SPDE（抛物 SPDE，热耗散型先验，生成图像）。

## 适用条件

$\mathcal{H}$ 可分、协方差算子迹类，Gaussian measure 与 Wiener 过程才良定义；$\mathbf{B}$、$\mathbf{G}$ 需满足可解性与正则条件；score 须以对数导数形式存在，需要 Cameron-Martin 空间；推导中 $\mathbf{G}$ 取常数。文本的离散吸收核不满足这些假设。

## 数据与规模

函数数据：Quadratic、Melbourne、Gridwatch，采样 1000 步。运动：HumanML3D 抽 100 条，长度 128。图像：MNIST、CIFAR-10、LSUN-church 128、AFHQ/FFHQ 256。参数量、token 与算力未报告。

## 主结果

- 函数生成的 kernel two-sample test power（越低越好）：Quadratic 4.2±0.3、Melbourne 0.2±0.1、Gridwatch 3.6±0.0；对比 SP-SGM 5.4/5.3/4.7，DDPM ≥99/3.3/16.6（表 1）。
- 图像 FID 在正文与图 5 间不一致：正文称 CIFAR-10 17.84、LSUN-church 29.09；图 5 标 MNIST 17.84、CIFAR-10 29.09、LSUN 17.94，正文的 AFHQ/FFHQ 数值也与图 5 不符，引用需注明冲突。
- 运动生成：HDM-SDE 与 DDPM 同架构、同损失，只把噪声换成 $\mathcal{H}$ 值 Wiener 过程；基线生成不出有意义的人体运动，HDM-SDE 可以（图 4，定量在表 A.2）。

## 作者承认的局限

图像生成与当前最好的扩散模型仍有性能差距；文章把框架视为打开“演化算子与样本空间”的探索口。

## 可支撑的论点

- 把 score 扩散推广到函数空间，必须把 score 换成对数导数算子，并额外要求迹类协方差；这是“扩散生成函数”的适用边界（定理 2.1）。
- 本文认为，这篇与 LLaDA 没有直接方法承继；文本的离散吸收过程不能套用其连续 Hilbert 假设。

## 可引用图

- 图 1（`images/caab7506a97bbaf589a629061d93e8829feaf7c3886ffe56e54b3b91cb3268ee.jpg`）：Hilbert 空间扩散、热耗散先验与图像生成的统一示意。
- 图 3（`images/48c1db429453b8360a726c57b8ff19336604c6a78db7bd3b54e3e8cb74982496.jpg` 等 4 张：`images/a1ed4b3779525d06ce0a19df0174dad2b80885f3fc151f09053e2959c21fa829`、`images/2f5bf7f49fce86a61b67f39c4b153aeb0d2521e4b159e9762b53656e6d4a4775`、`images/4df8840a987e6f9489758aab5f7ff4d2435b8a97225732b8a409b9c566203c1b`）：Quadratic 上真实函数、DDPM、NDP 与 HDM-SDE 的样本对比。

## 关联

前史（理论旁支）。它把连续扩散推广到函数空间，但不处理离散 token，也不构成 LLaDA 的直接前身。
