# Bhattacharya et al.（年份未标注） — ItDPDM: Information-Theoretic Discrete Poisson Diffusion Model

- 目录：`data/mineru/ItDPDM_Information_Theoretic_Discrete_Poisson_Diffusion_Model`
- 发表处：预印本（文中未标注会议或期刊）
- 机构：斯坦福大学电子工程系、俄克拉荷马大学计算机系、普渡大学电子与计算机工程系
- 类型：方法（含理论：非负离散数据的扩散与精确似然）

## 问题

非负离散数据（符号音乐、图像像素、计数）若用连续扩散，要先做 dequantization，学到的是 pdf 而不是 pmf；DTDS 方法如 LTJ 使用 ELBO 与变分相对熵，与真实似然没有精确关系，还要固定很多离散步。作者要一个直接在离散域、且与真实似然有精确关系的扩散模型。

## 方法

前向过程用 Poisson 通道 $z_\gamma\sim\mathcal P(\gamma x)$，从零光子（黑图）开始，而不是从白噪声开始。定义 Poisson Reconstruction Loss：$l(x,\hat x)=x\log(x/\hat x)-x+\hat x$。它是 Bregman 散度，最优降噪器是条件期望 $E[X|Z_\gamma]$。作者证明 I-MPRL 恒等式 $dI/d\gamma=\mathrm{mprl}(\gamma)$，由此得到 $-\log P(x)=\int \mathrm{mprl}\,d\gamma$；数值上用重要性采样算积分，并把不可达的最优降噪器换成神经网络，得到可计算的上界。采样从 $z=0$ 开始，按 $\gamma$ 逐步做 Poisson 重采样。另给出 tail bound 与 log-SNR 参数化。

## 数据与规模

合成实验含 6 个离散分布（各 50k 样本，3 层 MLP、64 个隐单元）。真实数据为 CIFAR-10（60k 张 32×32 图像，U-Net）与 Lakh MIDI（648,574 条 1024 个整数的序列，DenseDDPM/ConvTransformer）。CIFAR 与 LMD 均从零训练 600 epoch、100 个 log-SNR、学习率 $2\times10^{-5}$。参数量与总算力未报告。

## 主结果

- 合成 WD：PoissMix 0.99 vs DDPM 3.76/LTJ 1.21；ZIP 0.56 vs 2.31/0.69；Zipf 0.48 vs 1.51/0.73；YS 0.14 vs 0.32/0.17；但 NBinomMix 1.39 逊于 LTJ 1.15，BNB 0.67 略逊 0.65（表 1）。
- CIFAR-10 子集 NLL：ItDPDM 0.18/0.17（DDPM/IDDPM backbone），Gaussian+MSE 0.44/0.48，Gaussian+PRL 0.27/0.32，Poisson+MSE 0.23/0.22（表 2a）。
- LMD NLL：总数据 $4.61\times10^{-5}$ vs Gaussian+MSE 0.51；去掉休止符后 0.23 vs 1.41（表 2b）。
- 生成质量：相对 DDPM 的 FID dB 增量为 0.18，LTJ 0.30、D3PM 2.93；SSIM 0.91；音频 FAD 0.64 vs LTJ 0.66、D3PM 0.61（表 3）。似然最好，生成只是有竞争力。
- 交叉训练：Poisson+PRL 最优，Gaussian+PRL 也优于 Gaussian+MSE，说明 PRL 本身有独立贡献（表 2a、第 5.5 节）。

## 作者承认的局限

Limitations 明确写到：仍是 proof of concept，未达到真实生成任务的 SOTA；训练与架构调优有限，只训 600 epoch（LTJ 为 3600），logistic 采样参数未调；只做训练分布上的无条件生成，未做条件生成、先验错配或 OOD；绝对指标低于原论文，部分因为算力受限、只比较了低 SNR 去噪。

## 可支撑的论点

- 在离散非负数据上，Poisson+PRL 的 NLL 可比 Gaussian+MSE 低一个量级（CIFAR 0.18 vs 0.44，LMD $4.61\times10^{-5}$ vs 0.51），说明“精确似然目标”确实改变了优化对象（表 2）。
- PRL 的收益不只来自 Poisson 噪声：Gaussian+PRL 也优于 Gaussian+MSE，支持 Bregman 型重建损失本身的价值（表 2a）。
- 本文认为，它处理的是计数、像素与符号序列，不是词表 token 的分类扩散；不能与 LLaDA 的掩码语言建模直接比较，但可作为“离散扩散似然理论”的旁支（第 3 节）。

## 可引用图

- 图 4（`images/b99ecc5c2aa2592c61dfcd5ee7fe6dda93c7333f1c42b7a1c61617b2be66f9f6.jpg`）：Gaussian 从白噪声开始、Poisson 从零光子开始的两种扩散过程对比。
- 图 6（首幅，`images/b538f0570c68ee9aca5367e533658def90601a7d044dbac1142cee237cbb2a24.jpg`）：合成分布的真实与生成 PMF 对照，说明离散 pmf 的拟合。
- 图 7（`images/48689d52ff892353a331545315258183c20a8627c10dd6a6776228c33f12fc85.jpg`）：Gaussian 的 MSE 与 ItDPDM 的 PRL 随 log-SNR 的变化。

## 关联

前史（理论旁支）。它把离散扩散的似然与 Poisson 通道接起来，为“离散扩散为何能建模离散分布”提供理论背景，但不涉及 LLaDA 式掩码文本生成。
