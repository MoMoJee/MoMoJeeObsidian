# Austin et al. 2021 — Structured Denoising Diffusion Models in Discrete State-Spaces

- 目录：`data/mineru/Structured_Denoising_Diffusion_Models_in_Discrete_State_Spaces`
- 发表处：NeurIPS 2021
- 机构：Google Research, Brain Team
- 类型：方法（离散状态空间扩散的统一框架）

## 问题

此前的离散扩散只有 Hoogeboom 等人的多项式扩散，前向转移对所有类别一视同仁，无法表达“相近状态之间更容易跳转”这类结构，也没人在大规模词表上验证过。作者要把前向加噪过程本身当成设计对象，用不同的转移矩阵 $Q_t$ 塑造生成行为，并说明掩码式去噪、BERT、自回归都可以放进同一个框架。

## 方法

序列每个位置是 $K$ 类离散变量，前向一步写成 one-hot 行向量乘转移矩阵：$q(x_t|x_{t-1})=\mathrm{Cat}(x_{t-1}Q_t)$，多步边缘为 $q(x_t|x_0)=\mathrm{Cat}(x_0\bar Q_t)$，$\bar Q_t=Q_1\cdots Q_t$。转移矩阵只需行和为 1、且 $\bar Q_t$ 收敛到已知平稳分布。本文比较四类：均匀矩阵 $(1-\beta_t)I+\beta_t\mathbf{1}\mathbf{1}^\top/K$；吸收态矩阵 $(1-\beta_t)I+\beta_t\mathbf{1}e_m^\top$，即每个 token 要么不动、要么以 $\beta_t$ 概率跳进吸收态 $m$，$m$ 自身转移到自己的概率为 1，因此平稳分布是全部质量压在 $m$ 上的点分布，而不是均匀分布；离散高斯矩阵；按词嵌入近邻构造的矩阵。前向可闭式采样后，用网络预测 $\tilde p_\theta(\tilde x_0|x_t)$，再与后验 $q(x_{t-1}|x_t,x_0)$ 加权求和得到反向分布（式 4），这样反向转移的稀疏结构与 $Q_t$ 一致，也支持一次跳 $k$ 步采样。损失为变分下界加辅助交叉熵 $L_\lambda=L_{\mathrm{vb}}+\lambda\mathbb{E}[-\log\tilde p_\theta(x_0|x_t)]$（式 5）。噪声调度用互信息线性衰减到零，对吸收态模型恰好退化为 Sohl-Dickstein 的 $(T-t+1)^{-1}$。

## 数据与规模

文本用 text8（27 字符词表，长度 256）与 LM1B（8192 句片词表，长度 128），T5 编码器结构 12 层、70M 参数，训练 1M 步、batch 512。图像用 CIFAR-10，U-Net 约 36.6M 参数，训练 1.5M 步，TPUv2。时间步 $T=1000$。参数量与算力相对后来的语言模型很小。

## 主结果

- text8 字符级 NLL：吸收态模型 1.45 bits/char（1000 步）、1.47（256 步）、1.56（20 步），均匀扩散 1.61，同尺寸自回归 Transformer 1.23，Transformer-XL 1.08。表 1。
- LM1B 困惑度：吸收态 76.9（1000 步）、80.1（128 步）、83.6（64 步）；均匀扩散 137.9；同尺寸自回归 43.6，Transformer-XL 21.8。表 2。
- 采样速度：text8 吸收态模型比同尺寸自回归 Transformer 快约 20 倍；LM1B 生成一条 128 token 样本，64 步时 0.10 s，自回归 0.26 s。表 1、表 7。
- CIFAR-10：最好的 D3PM Gauss + logistic 得 IS 8.56、FID 7.34、NLL 3.435，超过 DDPM $L_{\mathrm{vb}}$ 的 NLL 3.70，但 FID 仍高于 DDPM $L_{\mathrm{simple}}$ 的 3.17。表 3。
- 词嵌入近邻扩散在 LM1B 上反而差于均匀扩散（困惑度 149.5 对 137.9），作者称这是意外的负结果。表 2。

## 作者承认的局限

文本生成仍不如 Transformer-XL 这类强自回归模型；图像质量仍不如连续扩散；IS/FID 依赖在特定数据分布上训练的神经网络，不能代表所有使用场景，只盯平均质量指标会掩盖应用差异。

## 可支撑的论点

- 吸收态扩散把“固定比例掩码的 BERT”与“逐个掩码的自回归”统一成同一前向过程的不同调度，是掩码扩散语言模型的理论出处（第 4 节、式 7）。
- 掩码式破坏在字符级与词级语言建模上都优于均匀破坏，说明“让模型看见哪些位置缺失”比“把 token 换成随机 token”更有效（表 1、表 2）。
- 本文认为，这篇的关键贡献不是结果数字，而是把 $Q_t$ 的选取从实现细节提升为建模选择；LLaDA 的 $1/t$ 加权损失与置信度重掩码，都能在这里找到对应概念。

## 可引用图

- 图 1（`images/1c3d9f07addb21e7ead0dd3bc139b66688d4e240df835cb8038ea24d863e6e27.jpg`）：量化 Swiss roll 上三种前向过程与对应 $Q$，一图说明转移矩阵决定几何。
- 图 2（`images/6af4c0b40c135f65e7a2f2f06679bf697def71fbccfdc8706945ec9c6db1b099.jpg`、`images/849f82bc75a3e7f5704c1e6495926313e439fd3b56a407c33353b1f121a5a8b6.jpg`）：左为 LM1B 困惑度随采样步数变化，右为吸收态模型生成与补全示例。
- 图 8（`images/348ab89550f46fab097c9e8a024411cf9bfeeda7e47ece46a3189e83607db540.jpg`）：text8 上 bits/dim 随推理步数下降，可说明少步采样的可行性。

## 关联

前史。吸收态 D3PM 是 LLaDA 直接继承的前向过程与损失形式；LLaDA 把 1000 步离散链换成连续时间 $t\sim U[0,1]$ 并补上 $1/t$ 的似然上界论证，其余结构（双向 Transformer、只算掩码位置、置信度重掩码）与此一致。
