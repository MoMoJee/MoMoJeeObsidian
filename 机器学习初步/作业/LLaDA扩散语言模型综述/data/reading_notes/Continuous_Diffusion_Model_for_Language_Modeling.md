# Jo & Hwang 2025 — Continuous Diffusion Model for Language Modeling

- 目录：`data/mineru/Continuous_Diffusion_Model_for_Language_Modeling`
- 发表处：arXiv 预印本（PDF 未标注会议）
- 机构：KAIST、DeepAuto.ai
- 类型：方法（连续扩散语言模型）

## 问题

离散扩散在状态间随机跳转，去噪时信息在跳转中丢失；连续扩散用于离散数据又明显落后于离散方法。作者认为关键是缺少离散扩散与连续流之间的明确联系。

## 方法

用 $p_i\mapsto\sqrt{p_i}$ 把类别分布映到正球面，把离散数据表示为球面连续点。作者证明离散扩散的转移分布可写成球面上连续流：掩码扩散对应起点为 mask 向量，均匀扩散对应起点为单纯形重心。生成过程由桥过程与 diffusion mixture 构造。训练用径向对称预计算 $\alpha_t,\rho_t$，以 Riemannian normal 近似桥过程转移分布，省去逐步模拟。目标化为交叉熵（式 15）并加时间重要性采样；大词表用 dimension splitting 拆成多个低维球面。

## 数据与规模

Text8：90M/5M/5M，序列 256，词表 28，12 层 DiT、92.4M 参数，1M 次迭代、batch 512。LM1B：序列 128，110M 参数，1M 次迭代。另有 CIFAR-10 与启动子 DNA（13.3M）。用 RTX A5000 与 H100，GPU 小时与总 token 数未报告。

## 主结果

- Text8 测试 BPC ≤1.32，优于 MD4 的 ≤1.37、MDLM 的 ≤1.40，差于 Transformer AR 的 1.23。表 1。
- LM1B PPL ≤28.44，低于 Diffusion-LM 的 ≤118.62，略高于 MDLM 的 ≤27.04，差于 Transformer 的 22.32。表 2。
- CIFAR-10 BPD ≤2.73，优于 MD4 的 ≤2.78 与 PixelCNN++ 的 2.92。表 3。
- 消融：漂移 MSE 目标 BPC ≤1.36，交叉熵 ≤1.34，加重要性采样 ≤1.32（表 5）；LM1B 不做 dimension splitting 的 NLL ≤11996.9，做了为 ≤428.5（表 6）。
- 用 Riemannian normal 替代模拟，训练约快 50 倍。第 3.3 节。

## 作者承认的局限

沿用 MDLM 超参，未搜索连续方法可能更合适的设置；只训练到 1M 次迭代，尚未收敛，作者用曲线外推称 10M 次后会超过 MDLM，但没有实际训练；与自回归仍有差距；只能生成不超过预设上限的长度。

## 可支撑的论点

- 连续扩散在似然上可接近离散掩码扩散：Text8 的 1.32 对 1.40、LM1B 的 28.44 对 27.04（表 1、表 2）。本文认为，掩码不是唯一路线。
- 本文认为，LM1B 仍落后 MDLM 1.4 PPL，且只跑到 1M 次迭代，不能据此说连续路线已追上掩码路线；它的价值更在于把掩码扩散解释成球面流的特例。

## 可引用图

- 图 1（`images/dbd0520e57a9e949fd9bfb89eaea0c7c3d05c5226b1bd02442b0f2e323f0cb11.jpg`）：离散转移与球面连续流示意。
- 图 2（`images/1e5f095e272f45573c01ecfe7e5af5ecf415af3f0b4da73bb94ec244b7b78eaa.jpg`、`images/0288afd801cd67b94baa8e91327db600d7aeb157a0963d3f5a54de31c67ffca7.jpg`、`images/ec276cf27ce29db093fcc0b41fc53bf7527c8fa02597ad05891a9012610b5fe2.jpg`）：近似与模拟分布的 MMD。

## 关联

同期。它与 LLaDA 平行，走连续几何路线；把掩码扩散视为球面流的特例，为吸收态掩码提供另一种解释。
