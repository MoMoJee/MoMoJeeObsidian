# Chen et al. 2023 — Analog Bits: Generating Discrete Data using Diffusion Models with Self-Conditioning

- 目录：`data/mineru/Analog_Bits_Generating_Discrete_Data_using_Diffusion_Models_with_Self_Conditioning`
- 发表处：ICLR 2023
- 机构：Google Research, Brain Team
- 类型：方法（用连续扩散生成离散数据）

## 问题

离散数据的强生成模型长期以自回归为主，计算与显存随序列长度二次增长，采样步数等于 token 数。连续扩散能并行细化，却只能处理实值数据；此前的离散扩散需要改写状态空间与转移核，FID 仍落后于自回归。

## 方法

把 $K$ 类变量写成 $n=\lceil\log_2 K\rceil$ 个二进制位，再线性映射为 $\{-1,1\}$ 的实数，称为 analog bit。模型用标准连续扩散和 $\ell_2$ 回归预测 $x_0$（式 2）；采样后阈值化还原成离散符号。Self-Conditioning 把上一步估计的 $\tilde{x}_0$ 与 $x_t$ 拼接送入网络，训练时 50% 概率把 $\tilde{x}_0$ 置零，且不反传，训练时间增加不到 25%。Asymmetric Time Intervals 在采样时把条件时间改成 $t'=t+\xi$，用来改善大步长去噪。

## 数据与规模

CIFAR-10 用 51M 参数 U-Net，1.5M 步、batch 128；ImageNet 64×64 用 240M 参数 U-Net，500K 步、batch 1024；FID 用 50K 样本对训练集计算。图像描述在 MS-COCO 2017，6 层 Transformer、512 维，每 token 15 bits、最多 64 token（960 bits）。无语言模型预训练。

## 主结果

- 表 1，CIFAR-10 类别像素（UINT8 RAND）：FID 6.93（无条件）、6.43（条件），自回归 Transformer 为 12.75，D3PM absorbing 30.97，D3PM uniform 51.27；连续 DDPM 为 3.17。摘要报告参数量约为自回归基线的 1/3，采样 100 步对 3072 步。
- 表 1，有序编码：UINT8 为 3.48/2.72，Gray Code 为 3.86/2.94。
- 表 3，MS-COCO 图像描述：10 步时 BLEU-4 34.5、CIDEr 1.13、ROUGE-L 0.57；自回归基线为 33.9、1.18、0.57。5 步降到 31.5、1.00、0.55。
- 表 4，非对称时间间隔把 5 步的 BLEU-4 从 17.1（$\xi=0$）提到 31.5（$\xi=3$），10 步从 17.6 提到 34.6。

## 作者承认的局限

结论明确说，生成好样本仍需相当多推理步。正文报告，ImageNet 64×64 的离散生成难于 CIFAR-10；UINT8 RAND 从 100 步增到 400 步反而更差。图像描述步数过少会出错，bit 级小差异可能对应完全不同的词。

## 可支撑的论点

- 连续扩散配合 analog bits 可以在离散图像上超过当时最好的自回归模型，说明离散数据不必依赖离散状态空间（表 1）。
- 本文认为，这条路线保留连续高斯扩散，LLaDA 直接在 token 上做掩码扩散；引用时应放在“离散生成的连续扩散前史”，不能当作掩码扩散的直接证据。

## 可引用图

- 图 1（`images/09dfc06f1c1f970018cf121a2f85657363e2457ed2cf77d5bee4be558c35f359.jpg`）：离散符号→二进制位→analog bits→连续扩散→阈值还原的完整流程。
- 图 2（`images/457853455a4d7527ef7c8e310e1a3d6775fdffb5e8c31a45953abca78fcd2fdf.jpg`）：标准反扩散与 Self-Conditioning 的对比，说明上一步 $\tilde{x}_0$ 如何回送进网络。

## 关联

前史。它提供连续扩散生成离散 token 的另一条早期路线，与 LLaDA 的掩码扩散形成对照。
