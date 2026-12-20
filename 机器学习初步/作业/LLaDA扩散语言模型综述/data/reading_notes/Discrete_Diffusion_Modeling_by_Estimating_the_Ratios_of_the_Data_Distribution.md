# Lou et al. 2024 — Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution

- 目录：`data/mineru/Discrete_Diffusion_Modeling_by_Estimating_the_Ratios_of_the_Data_Distribution`
- 发表处：ICML 2024
- 机构：斯坦福大学
- 类型：方法

## 问题

离散扩散长期缺少像连续 score matching 那样统一、可扩展的训练目标。均值预测实际在学后验密度；比值匹配需要专门且昂贵的网络结构；concrete score matching 的 $\ell^2$ 损失不惩罚负值或零值，训练会发散。

## 方法

用连续时间 Markov 过程 $d\mathbf{p}_t/dt=Q_t\mathbf{p}_t$ 定义前向，反向需要 concrete score $\mathbf{p}_t(y)/\mathbf{p}_t(x)$（式 3）。提出 score entropy（式 5）：由 $F=-\log$ 的 Bregman 散度导出，对正值比值有定义，最优解即真实比值（命题 3.2），梯度自带 $1/s$ 的对数障碍，保证输出非负。用 denoising score entropy（式 7）做可扩展训练，并证明扩散加权形式是负对数似然的上界（定理 3.6）。转移矩阵取 uniform 或 absorb（[MASK]）两种结构（式 15–16），只需建模 Hamming 距离 1 的比值，网络输出 $d\times n$。采样用 $\tau$-leaping 与 Tweedie $\tau$-leaping；由 Bayes 规则，无条件学到的比值可直接用于任意位置提示与填充（式 22）。

## 数据与规模

DiT 架构加旋转位置编码；评测用 text8、One Billion Words 与 OpenWebText（GPT-2 零样本任务）。分 small 与 medium 两档，参数量比同配置 Transformer 多约 5–10%；算力未报告。

## 主结果

- 表 1 零样本困惑度（small）：WikiText2 ≤41.84 对 GPT-2 42.43，PTB ≤114.24 对 138.43，WikiText103 ≤40.62 对 41.60；LAMBADA ≤50.92 不如 45.04，1BW ≤79.29 不如 75.20。
- 表 1（medium）：WikiText2 ≤31.04 对 31.80，PTB ≤87.12 对 123.14，WikiText103 ≤29.98 对 31.39；LAMBADA 与 1BW 仍落后。
- 表 3 1BW：SEDD Absorb ≤32.79，自回归 Transformer 31.98，DiffusionBERT ≤63.78，D3PM ≤77.50。
- 表 2 text8：SEDD Absorb ≤1.39 BPC，自回归 1.23，D3PM Absorb ≤1.45。
- 图 1：32 步即可匹配 GPT-2 质量（少 32 倍评估），2048 步时困惑度好 6–8 倍。
- 表 5 MAUVE：标准提示 0.957，高于 GPT-2 核采样 0.955；填充 0.942，SSD-LM 0.919。

## 作者承认的局限

没有单列 Limitations。第 6 节承认与现代大模型差距仍大；推理约 100 步才与自回归同速；未系统探索噪声计划与损失加权。

## 可支撑的论点

- 离散扩散在 GPT-2 规模可以做到与自回归相当的似然，并在部分零样本任务上超过 GPT-2（表 1、表 3）。
- 本文认为，比值参数化让任意位置提示成为 Bayes 规则的直接推论，这是 LLaDA 那类掩码模型“任意顺序生成”的理论旁证；但 SEDD 用 score entropy，LLaDA 用 $1/t$ 加权掩码交叉熵，不能混为一谈。

## 可引用图

- 图 1（`images/095460491771f1be6c04501f19b2f1e460e602f42903ec9b2557828335e6ccaa.jpg`）：生成困惑度随采样步数的变化及生成样例，说明计算换质量。

## 关联

前史（另一条理论路线）。它证明离散扩散能在语言建模上接近自回归，为 LLaDA 提供信心与对照；但 LLaDA 用吸收态掩码加简单交叉熵，没有沿用 score entropy。
