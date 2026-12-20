# Sohl-Dickstein et al. 2015 — Deep Unsupervised Learning using Nonequilibrium Thermodynamics

- 目录：`data/mineru/Deep_Unsupervised_Learning_using_Nonequilibrium_Thermodynamics`
- 发表处：ICML 2015
- 机构：Stanford University、UC Berkeley
- 类型：方法（扩散概率模型首次提出，前史）

## 问题

概率模型长期在可计算与灵活之间取舍：简单分布描述不了复杂结构，能量模型算不出归一化常数。作者要一种能精确采样、低成本评估似然、可做后验推断的模型。

## 方法

用固定马尔可夫链把数据逐步扩散到简单分布（各向同性高斯或独立二项），再学习同函数形式的逆向链。训练最大化下界 $K$（式 51）：每步是前向真实后验与逆向转移的 KL，加可解析熵项。高斯只回归均值与协方差，二项只回归翻转概率。模型可与任意外部分布 $r(x)$ 相乘，用于去噪、修复与后验采样；每步熵有界（式 24）。

## 数据与规模

swiss roll、长度 20 二值心跳、MNIST、CIFAR-10、树皮、dead leaves。模型为 MLP 或径向基网络；图像 $T=1000$（树皮 500），二值 $T=2000$。参数量、token、算力未报告。评测为留出集对数似然与修复定性结果。

## 主结果

- 二值心跳序列下界 $K=-2.414$ bits/序列，真实分布 $-2.322$ bits/序列，作者称“几乎完全学会”。第 3.1.2 节、表 1。
- CIFAR-10 下界 $K=5.4\pm0.2$ bits/pixel，比各向同性高斯零模型好 $11.5\pm0.2$ bits/pixel。表 1。
- Dead leaves 对数似然 1.489 bits/pixel，优于 MCGSM 的 1.244；MNIST 317±2.7 bits，差于 Stacked CAE 的 174±2.3，与 Deep GSN 的 309±1.6 接近。表 2。
- 图 5 对树皮图像做 100×100 区域修复，裂缝等长程结构能被补全。

## 作者承认的局限

未单列 Limitations。方法部分只说明计算量是“每步函数代价 × 时间步数”，没有把它写成局限。

## 可支撑的论点

- 这篇给出扩散模型的存在性证明：离散状态（二项/比特翻转）也能逐步加噪与逆向去噪，逆向核保持同族。本文认为，LLaDA 的吸收态掩码前向源自这条思路。
- 本文认为，它与 DDPM 的分工应写清：前者提供“离散扩散可行”的框架与下界原型，后者提供可扩展到高维的噪声预测参数化；LLaDA 的理论血统同时来自两者。

## 可引用图

- 图 1（`images/5934ff8e40590bff0a64bb19365d473ad561e552b00b794458f61f1b27ffe08d.jpg`）：swiss roll 的前向、逆向轨迹与漂移项。
- 图 2（`images/8ec3e2c3f0ab3be3413f3d278cf19fad66b9fa739821274a59d6a711c655e7e3.jpg`、`images/78b1039dc3582bde6f09f7d50919003b7a1f4f7e19664be0ade8f91b3a47ac7f.jpg`、`images/683fa0216dfca6eeb021bedfcff95478e987927c82296e2a8149ac0e7ab07696.jpg`）：二值序列扩散，对应离散状态的掩码前身。

## 关联

前史。它给 LLaDA 的是“离散状态也能做扩散”的合法性与逐步 KL 下界形式；D3PM、MDLM 把二项转移具体化为吸收态掩码。
