# Ye et al. 2025 — Beyond Autoregression: Discrete Diffusion for Complex Reasoning and Planning

- 目录：`data/mineru/Beyond_Autoregression_Discrete_Diffusion_for_Complex_Reasoning_and_Planning`
- 发表处：未标注（预印本）
- 机构：香港大学、华为诺亚方舟实验室
- 类型：方法（机制分析＋MGDM）

## 问题

自回归模型在需要前瞻的规划任务上接近随机，增加推理期搜索或回溯监督又会推高成本、拉长输入。作者要从“子目标不平衡”解释这一失败，并给出训练侧的改法。

## 方法

作者把吸收态离散扩散的损失写成对每个 token 的加权交叉熵之和（式 5–6），每个掩码水平 $x_t$ 是同一序列的一个视图。AR 只给左侧上下文，难子目标在固定条件下反复出现，数据效率低；扩散在不同掩码视图下学习同一 token，难子目标因此获得更多可学信号。MGDM 在序列级权重 $w(t)$ 之外再加 token 级权重 $v(x_{t,n})=\alpha(1-e^{-u})^\beta$（式 8），压低易 token、抬高难 token。推理用 easy-first TopK 解码。

## 数据与规模

合成规划任务 50k 条，3 层、约 6M Transformer；Countdown 每个子任务 500k 条；Sudoku 100k 训练、1k 测试；3-SAT 在 5/7/9 变量下分别 50k/50k/100k。训练与采样用 8×V100-32G。对照包括 GPT-2 6M/85M/303M、LLaMA 7B/13B、VDM、D3PM、RDM 与 GPT-4 prompting。

## 主结果

- Countdown 4：MGDM 85M 为 91.5%，GPT-2 85M 为 45.8%，LLaMA 13B 为 51.1%；Countdown 5 为 46.6% 对 5.1%（表 1）。
- Game of 24：MGDM 76.0%，GPT-4 ToT 74.0%；token 消耗分别为 ×1 与 ×186（表 2）。
- Sudoku：6M MGDM 解出 100%，LLaMA 13B 为 32.9%（图 4 左）。
- SAT：变量从 5 增到 9，两模型都下降，差距随难度扩大（图 4 右）。
- 消融：token 重加权优于只做序列重加权，TopK 优于随机；Sudoku 上线性序列权重加 token 权重可达 91.5%（表 3）。
- 只用 1 步扩散时速度约为 AR 的 10 倍，Countdown 4/5 准确率为 75%/12.7%，AR 为 45.8%/5.1%（图 6a）。

## 作者承认的局限

未单列 Limitations。结论只总结 AR 在规划上的缺陷，没有列出方法自身的适用边界。

## 可支撑的论点

- 在输出短、约束强的规划任务上，扩散的多视图训练能学到 AR 因单向条件而学不到的难子目标，且不靠推理期搜索（表 1、表 2）。
- 本文认为，这些任务的词表和输出长度都很小，6M 模型即可满分，结论不能直接外推到开放文本；作者也未报告在自然语言语料上的困惑度。

## 可引用图

- 图 1（`images/257e46ed39cb779c8b36048cbc395a71af2e3a887f009e35b8fd200a25b5ab29.jpg`）：带干扰边的规划任务，说明 planning distance 如何定义。
- 图 2（`images/6ddee3ff10263c8ee2d7685588bd94b697ebf854c8e63dde5facd87dd16b68b4.jpg`、`images/1b727396d33b0a7f339627dcba047b6dcf8a898610d2a093ef4796a93152914b.jpg`）：不同方法的准确率与“解出各 PD 所需数据量”，是子目标不平衡的主要证据。
- 图 4（`images/97eb90406b64ce24c96e13caa5b6b392648888bf0d020859cb798cbb2993263a.jpg`、`images/9e680ffa67be41f01e844480585b92d843154f322252c4a1dc07c766358c6ff8.jpg`）：Sudoku 与 SAT 的规模趋势。

## 关联

前史。为“扩散相对 AR 的建模优势”提供任务层证据，是 LLaDA 之前一条独立的动机线。
