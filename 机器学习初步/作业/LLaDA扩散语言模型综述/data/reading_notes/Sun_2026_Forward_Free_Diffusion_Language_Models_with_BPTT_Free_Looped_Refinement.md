# Sun et al. 2026 — Forward-Free Diffusion Language Models with BPTT-Free Looped Refinement

- 目录：`data/mineru/Sun_2026_Forward_Free_Diffusion_Language_Models_with_BPTT_Free_Looped_Refinement`
- 发表处：未报告（预印本，正文无会议信息）
- 机构：佐治亚理工学院
- 类型：方法（无前向过程的扩散语言模型 FReDA）

## 问题

掩码扩散的前向过程是人为规定的：每个 token 要么保持不变，要么落进同一个 [MASK]，中间状态与采样时真正出现的草稿和错误并不一致。作者认为离散语言空间没有天然的邻域结构，无论均匀、吸收态还是嵌入近邻，都是“数学上方便”而非“生成时有用”的破坏方式。他们问的是能否干脆不设前向过程。

## 方法

把扩散写成递归边缘精化：初始草稿分布 $p_{\theta,T}$ 先尽量贴近数据分布 $p_0$（式 6），再用学习到的转移核 $K_{\theta,t}$ 逐次把当前边缘 $p_{\theta,t}$ 推向 $p_0$（式 8、9）。中间状态直接取模型自己生成的草稿 $\mathbf{x}'\sim p_{\theta,t}$，因此不需要预设的破坏核。由命题 1 的耦合上界，边缘目标可用 $-\mathbb{E}\log K_{\theta,t}(\mathbf{x}|\mathbf{x}')$ 替代（式 11），无需近似后验。两种参数化：自精化按 token 分解直接改写草稿（式 12、13）；Best-of-N 先采样 $N$ 个候选，再用共享主干加打分头 $Q_\psi$ 选一个，选择用 Gumbel-Max 写成概率形式（式 15–17），打分头用式 18 的对比目标训练，提议分布取 stop-gradient。训练时只保留最后一轮精化的梯度，前面几轮 detach，因此不做跨轮 BPTT；主干逐轮复用，构成“草稿空间”的 Looped Transformer。

## 数据与规模

从 Qwen3-4B-Base 继续预训练，语料 10B token，已对评测集去污染。块大小 4，块内双向、块间因果；精化轮数上限 $K=3$，Best-of-N 取 $N=4$；64 张 GH200，全局 batch 128。两阶段：8B token 训自精化，剩 2B token 分叉训两个变体。评测 MMLU、GPQA-D、GSM8K、MATH-500、HumanEval、HumanEval+。

## 主结果

- FReDA-4B（Best-of-N）在 MMLU 69.11、GPQA-D 36.27、GSM8K 84.15、MATH-500 53.00、HumanEval 63.41、HumanEval+ 59.76；自精化对应 69.11 / 36.27 / 83.55 / 51.98 / 60.98 / 58.54。表 1，5-shot 与 4-shot 设置。
- 同表对比：LLaDA-8B-Base 为 65.90 / 25.20 / 74.37 / 39.60 / 35.40 / 31.10；Dream-7B-Base 为 69.50 / 36.60 / 81.00 / 39.20 / 57.90 / 50.00；Qwen3-4B-Base 为 71.76 / 33.68 / 84.99 / 52.60 / 65.24 / 57.93。
- 与同数据同初始模型训练的 BlockDiff-4B 相比，全基准平均高 5.06%（正文 4.1）。训练 token 只有 10B，作者指出 Dream-7B 用 600B、TiDAR-8B 用 50B。
- 精化轮数：整体准确率从 1 轮的 25.9% 升到 5 轮的 56.3%，1→3 轮的提升原文写作“nearly 30%”，之后趋平。图 1。
- 速度：在 1.5–2.5 token/前向区间准确率比扩散基线高至少 10%，同质量下平均加速 1.5–1.8 倍。图 2。Best-of-N 的 $\tau=0.1$ 最佳，比自精化平均高 1.32%。表 2。

## 作者承认的局限

未单列 Limitations 章节。3.4 节只说明潜在空间 Looped Transformer 可能保留更丰富的隐状态，FReDA 把循环状态限制为词表对齐的草稿，换取直接监督与可分支，作者把它定位为互补设计。

## 可支撑的论点

- 把中间状态换成模型自生成草稿后，4B 模型能在推理与代码任务上超过 7–8B 掩码扩散基座，说明前向破坏核的选择是离散扩散的性能瓶颈之一（表 1）。
- 只对最后一轮反传即可训练多轮精化，这为“推理时多花算力”提供了不必付 BPTT 代价的训练路线（3.3、3.4 节）。
- 本文认为，表 1 的对比是不同训练数据与 token 预算下的跨论文拼接，10B 对 600B 的差距不能直接读成方法优势；GPQA-D 上 Dream-7B 的 36.60 仍略高于 FReDA 的 36.27。

## 可引用图

- 图 1（`images/025a063d632132c62603f5e3d23654e5b58e4c62d305e2ca0ab3adc9b48e5d82.jpg`、`images/74882e9a4ae239f4ce2c235a05bfa56b4f9ff23e7323be2d86fbe52f52345877.jpg`、`images/715622ecccc6cf05b9fd8ade7e540bb9e3faf2b4b9d40a709ba151f8e211e843.jpg`）：三轮精化下准确率随轮数上升，说明“多轮改写”本身有效。
- 图 2（`images/3feb8acc693c0f349cae9a33a3009c1326c958db08eaeadc443ccbd3dc7fdb52.jpg`）：准确率对 token/前向的 Pareto 前沿，适合与 LLaDA 类并行解码的速度–质量权衡并列。
- 图 3（`images/f0f6d8479eef2871751774dd1ce5f4a0ad8321c2d1a4fa0e0a5c4145714ad2af.jpg`）：自精化与 Best-of-N 的注意力掩码，能说明干净前缀与候选隔离的机制。

## 关联

批评与扩展。它把 LLaDA 所依赖的吸收态前向过程当作问题来源，改用自生成草稿；但仍保留块内双向、块间因果的并行解码结构，属于对掩码扩散范式的改造而非抛弃。
