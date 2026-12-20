# Zhang et al. 2026 — A Continuous-Time Reinforcement Learning Framework for Fine-Tuning Discrete Diffusion Models

- 目录：`data/mineru/A_Continuous_Time_Reinforcement_Learning_Framework_for_Fine_Tuning_Discrete_Diffusion_Mode`
- 发表处：预印本（转换稿未标注会议或期刊；参考文献含 2026 年条目）
- 机构：未标注；致谢提到 Columbia–CityU/HK 合作项目
- 类型：方法（RL 后训练）

## 问题

离散扩散的采样不可微，任意顺序解码的轨迹似然又难以计算，GRPO 类方法只能用终局奖励、似然估计粗糙。已有方法缺少统一的 MDP 表述，中间 token 的 credit assignment 很弱。

## 方法

把去噪写成受控 CTMC，动作取去噪器的词表概率向量（或 score），策略是单纯形上的分布；由此推出瞬时优势率 $q(t,x,a)$ 与策略梯度，得到连续时间 PPO/GRPO。对掩码扩散，反向速率写成 $Q^\theta_t(x,x^{\backslash i}\odot j)=p^\theta_i(x)_j/(1-t)$，每步只对被选中的高置信位置算概率比。目标含终局奖励 TRF、中间奖励 IRF 与对预训练模型的 KL 惩罚；用轨迹子采样（每轮抽 $N$ 个去噪步）估计 GRPO 损失，取 $N=8$。

## 数据与规模

LLaDA-8B-Instruct，1k 步/任务，补全长度 128 与 256；LoRA $r=128$、$\alpha=64$，7 张 L40S，batch 6/GPU、梯度累积 2，组大小 $G=6$；代码任务用 KodCodeLight-RL-10K。合成实验为 90×90 网格、CPU。预训练 token 数与总算力未报告。

## 主结果

- 数学（0-shot，1k 步，表 1）：GSM8K 128/256 为 76.7/80.3，d2 为 74.8/78.9，SPG 为 75.7/78.1；MATH-500 为 32.6/38.2，d2 为 32.2/37.8；Countdown 128 为 64.8，SPG 为 64.9；Sudoku 为 88.2/51.7，d2 为 29.9/21.4。
- 代码（表 2）：HumanEval 128/256 为 62.8/66.2，d2 为 39.6/48.7；MBPP 为 52.9/57.7，d2 为 45.6/46.8。
- 合成棋盘（表 4，400 次迭代）：PPO 的 KL 0.00044、平均奖励 2.793；DAM 0.004、2.560；d1 0.0769、2.282；最优 0、2.850。
- Sudoku 训练奖励在 1k 步到 0.92，d2 收敛更慢，d1 与 SPG 停在约 0.25；作者把差距归因于中间奖励抑制了终局奖励 hack。图 2。
- 轨迹子采样 $N=8$ 与 16、32 的性能接近而前向次数更少。图 3。

## 作者承认的局限

原文没有单列 Limitations；作者在正文和未来工作中写明：精确轨迹似然需要沿轨迹多次前向，成本随 prompt batch、组大小和步数增长；补全长度 256 时所有方法在 Sudoku 上都崩溃；只做了 1k 步、单一 8B 基座；未来工作要减少重要性比值的函数评估并改进 PPO 效率。

## 可支撑的论点

- 在 LLaDA-8B 上，带中间奖励的 CTRL 在 Sudoku 128 达到 88.2，而 d2 为 29.9、SPG 为 26.1（表 1，0-shot，1k 步）。
- 本文认为 Sudoku 的差距更可能来自中间奖励抑制 reward hacking；连续时间形式的作用在这组实验里不容易与奖励设计分开。128 长度下 GSM8K 只比 d2 高 1.9（76.7 对 74.8），MATH-500 只高 0.4（32.6 对 32.2）。

## 可引用图

- 图 1（`images/d0993f9e83cc3ba787b8ec591d57321cd3eab734c7fcb640b386ea69b1651ab2.jpg`）：PPO、DAM、d1 在棋盘目标上的收敛对比，能说明连续时间 PPO 的收敛路径。
- 图 2（`images/fdb49e958e2ef1e2ce701f6aa9a78d681896c7ce36272d83fee81f6fc46df123.jpg`）：LLaDA 上四种方法的正确率奖励曲线，适合展示 Sudoku 的分离。
- 图 5（`images/0fcc2ef98fae5c310894889c77f4036e5cc3cb1ffedd7c4f780a453a33487de9.jpg`）：Sudoku 中间奖励的收敛，能说明 IRF 如何抑制 reward hacking。

## 关联

扩展。把 RL 后训练用于 LLaDA 类掩码扩散，属于 LLaDA 主线在推理与代码任务上的方法扩展。
