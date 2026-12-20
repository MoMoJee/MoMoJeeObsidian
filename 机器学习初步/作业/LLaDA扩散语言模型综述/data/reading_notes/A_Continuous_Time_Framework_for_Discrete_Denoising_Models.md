# Campbell et al. 2022 — A Continuous Time Framework for Discrete Denoising Models

- 目录：`data/mineru/A_Continuous_Time_Framework_for_Discrete_Denoising_Models`
- 发表处：NeurIPS 2022
- 机构：University of Oxford 统计系、CNRS ENS Ulm
- 类型：方法（理论框架）

## 问题

此前离散扩散都在离散时间训练与采样，必须事先切分时间网格，模型只会在固定时间点去噪，反向过程只能用祖先采样；离散状态空间也缺少连续时间下的误差界。作者要把前向加噪、反向生成和训练目标都放到连续时间上。

## 方法

把前向加噪写成速率矩阵 $R_t$ 控制的连续时间马尔可夫链（CTMC），用 Bayes 式得到反向速率 $\hat R_t$，以连续时间 ELBO 训练 $p^\theta_{0|t}$。为处理高维，前向按维度分解，使每次转移只改一个维度；反向用化学物理中的 tau-leaping 一次推进多个维度，再加 predictor-corrector 步，校正速率取 $R_t^c=R_t+\hat R_t$。作者给出生成分布与数据分布的总变差界，误差随步长 $\tau$ 线性下降、维度最坏二次增长。

## 数据与规模

CIFAR-10（32×32×3，256 级）、Lakh 单声部钢琴卷（状态数 129、维度 256，用前 2 小节条件生成后 14 小节）、二维合成数据（状态空间大小 32）。时间区间 $T=1$；主表用 1000 次 $p^\theta_{0|t}$ 评估。模型参数量与训练算力未报告。

## 主结果

- CIFAR-10：τLDR-0 的 IS 8.74、FID 8.10、ELBO -3.59；加 10 步 corrector 的 τLDR-10 为 9.49、3.74、-3.59；D3PM Gauss 为 8.56、7.34、-3.44；DDPM 为 9.46、3.17、-3.75。表 1，5 万生成样本。
- 音乐：τLDR-0 Uniform 的 Hellinger 0.3765、离群比 0.1106；τLDR-2 为 0.3762、0.1091；D3PM Uniform 为 0.3839、0.1137。表 2，每首测试曲 5 次采样。
- 合成数据：$\tau=0.004$ 时 tau-leaping 的边际分布与精确模拟接近，$\tau=0.1$ 时明显变差。图 3。
- 误差界：总变差不超过反速率误差项、随 $\tau$ 线性的离散化项和混合项之和，维度最坏二次。定理 1。

## 作者承认的局限

采样需要大量模型评估；CIFAR-10 上仍略落后连续状态模型（FID 3.74 对 DDPM 3.17、NCSN 2.20）；ELBO 低于 D3PM；只关注样本质量，未把模型用于似然估计或压缩。第 7 节。

## 可支撑的论点

- 连续时间 CTMC 形式把离散扩散从固定时间网格中解放出来，tau-leaping 加 corrector 使 CIFAR-10 FID 从 D3PM Gauss 的 7.34 降到 3.74，代价是 1000 次网络评估（表 1）。
- 本文认为，这套框架是 LLaDA 所用吸收态掩码扩散的理论前身之一：把吸收态速率代入即可得到掩码扩散的连续时间极限；但本文没有文本实验，不能直接支撑 LLaDA 的语言建模结论。

## 可引用图

- 图 1（`images/e01a37dc0d08b2ab46280b5ec3f47462174e70fde113e73a2706fb8f288a99c0.jpg`）：前向破坏速率 $R_t$ 与反向生成速率 $\hat R_t^\theta$ 的关系，适合讲清 CTMC 反转。
- 图 2（`images/ec81a03b2ad7034bcca950e9f54a107aacde80bb8c51ec08235b2623497d43bd.jpg`）：一步 tau-leaping 同时改多个维度的可视化，是采样机制的核心图。
- 图 3（`images/9ef03e7cd307f312db9e530ca9d32c80003e8998938283a74d609f8149f84381.jpg`）：$\tau$ 变小时 tau-leaping 逼近精确模拟，能说明误差界里的步长项。

## 关联

前史。它给出离散扩散的 CTMC 与 ELBO 基础，LLaDA 的掩码过程是其中吸收态速率的特例。
