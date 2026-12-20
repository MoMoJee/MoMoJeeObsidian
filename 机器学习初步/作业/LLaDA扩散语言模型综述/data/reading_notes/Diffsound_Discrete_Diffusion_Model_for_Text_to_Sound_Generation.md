# Yang et al. 2023 — Diffsound: Discrete Diffusion Model for Text-to-sound Generation

- 目录：`data/mineru/Diffsound_Discrete_Diffusion_Model_for_Text_to_Sound_Generation`
- 发表处：IEEE 期刊（正文未标刊名与卷期）
- 机构：未标注
- 类型：应用（文本到声音生成）

## 问题

文本到声音的研究很少。已有的两阶段方案用自回归 token 解码器逐 token 预测 mel 谱 token，存在单向偏置与误差累积，生成时间还随音频时长线性增长。作者要换掉这个解码器，而不是改文本编码或声码器。

## 方法

框架分四段：文本编码器（BERT 或 CLIP）、VQ-VAE、token 解码器、MelGAN 声码器。VQ-VAE 把 860×80 的 mel 谱压成 53×5=265 个 token，码本 256、向量 256 维。Diffsound 用离散扩散替代 AR：定义 uniform、mask（吸收态）、mask+uniform 三种转移矩阵（式 13/16/19），采用线性调度；损失为 VLB 加 $\lambda\mathcal{L}_{x_0}$（λ=1e-4，式 25），网络预测无噪 token 分布后再算后验（式 23）。推理可用时间步长 $\Delta_t$ 跳步（式 26）。为补数据，用 MBTG 从 AudioSet 事件标签造带 [MASK] 的描述，并按单事件/多事件分两阶段做课程学习预训练。

## 数据与规模

AudioCaps 训练 49,256、验证 494、测试 957，评测在验证集；AudioSet 约 190 万条 10 秒片段，预训练只用约 45%。模型 19 层、16 头、1024 维；默认 T=100；16×V100 训 2 天（AudioCaps），32×V100 预训练 8 天；VQ-VAE 用 8×V100 训 9 天；vocoder 单 P40 训 20 天。

## 主结果

- 表 I：MOS 3.56，AR 2.786，真值 4.116；相关性 3.833 对 2.747。
- 表 II：FID 9.76 对 AR 16.87，KL 4.21 对 5.31，SPICE 0.103 对 0.088，CIDEr 0.36 对 0.22（AudioSet 码本 + CLIP）。
- 表 III：生成 10 秒 mel 谱，AR 需 23.24 s；Diffsound 在 T=100、$\Delta_t$=1 时 4.96 s，T=25、$\Delta_t$=7 时 0.53 s（FID 16.76），约 43 倍加速。
- 表 IV：mask+uniform、最终掩码率 0.9 的 FID 9.76，优于纯 uniform 的 10.14 与纯 mask 的 11.5。
- 表 VI：预训练加课程学习 FID 8.27、KL 4.11；表 VII 按 SPICE/CIDEr 选 top-2，CIDEr 从 0.36 升到 0.71。

## 作者承认的局限

框架不是端到端：VQ-VAE、token 解码器、vocoder 分开训练，作者认为这样可能不是最优，后续要做端到端系统。

## 可支撑的论点

- 离散扩散在音频 token 上同时改善质量与速度：MOS 3.56 对 2.786，10 秒片段解码 4.96 s 对 23.24 s（表 I、III）。
- 本文认为，mask+uniform 优于纯 mask（表 IV）说明“全掩码”不是离散扩散的唯一选择，这一经验对后来文本侧的转移核设计有参考价值。

## 可引用图

- 图 1（`images/34de5284b6e6b27d95e6080f45e598f2b326b68e860804545f49aed93784dc51.jpg`）：四段式框架，以及 AR 与 Diffsound 两种解码路径的对照。
- 图 2（`images/91f459746c80f4e296eab0b61e93f22b2f93b4a1dd06bba839becc6cd8456b05.jpg`）：VQ-VAE 的编码、量化、解码与判别器结构。

## 关联

前史。把离散扩散用于非文本 token 的非自回归解码，早于 LLaDA 的大规模文本验证；与文本掩码扩散共享吸收态与并行细化，条件端换成声学 token。
