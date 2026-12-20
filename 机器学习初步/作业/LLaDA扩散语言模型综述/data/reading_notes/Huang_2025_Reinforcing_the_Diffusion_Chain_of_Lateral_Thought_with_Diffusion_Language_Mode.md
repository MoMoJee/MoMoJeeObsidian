# Huang et al. 2025 — Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models

- 目录：`data/mineru/Huang_2025_Reinforcing_the_Diffusion_Chain_of_Lateral_Thought_with_Diffusion_Language_Mode`
- 发表处：预印本（文中未标注会议或期刊）
- 机构：浙江大学、西湖大学 MAPLE Lab、Matterwave Intelligence、西湖高等研究院
- 类型：方法（强化学习后训练）

## 问题

CoT 受因果注意力限制，只能单向、顺序地推理；扩散语言模型的反向过程本来可以双向、非线性地生成，但已有 RL 只把最终回复当作动作，忽略了中间去噪步。作者要把整条反向扩散轨迹当作“横向思考链”来强化。

## 方法

把每个去噪步的输出 $x_n$ 视为动作，策略 $\pi_{\theta,n}$ 由模型在该步的转移概率给出；用最终答案的 0/1 可验证奖励做 GRPO，对整条轨迹逐步反传并累加梯度。SEDD 上用 concrete score 的 $\tau$-leaping 转移概率构造策略；LLaDA 上把“选哪些 token 解掩”也纳入动作：UPM 用最后一层隐状态加上 step 与 mask 指标的 AdaLN 打分，按 Plackett–Luce 采样 top-$K$ 解掩集合，再乘 token 预测概率。UPM 只增加一个 Transformer block，计算开销很小。

## 数据与规模

SEDD 400M：Sudoku 4×4 用 5 万题，GSM8K-Aug 过滤后 382,553 例，8 张 H800。LLaDA-8B：数学用 GSM8K 7.5K + MATH 7.5K，代码用 KodCode 过滤后 48.9K（约 12M token），16 张 H800；数学 140 次迭代约 63 GPU 天，代码 240 次迭代约 127 GPU 天。生成长度 256，块长 8，64 步。

## 主结果

- SEDD 400M：Sudoku 96.2% vs DoT 79.4%；GSM8K-Aug 57.0% vs DoT 53.5%（表 1）。
- LLaDA-8B 零样本：GSM8K 88.1%（相对 LLaDA 78.3，+9.8）、MATH 44.6%（+5.7）、MBPP 51.6%（+11.4）、HumanEval 59.1%（+19.5）（表 2）。
- 只训 UPM、冻结 LLaDA：GSM8K 从 47.27% 升到 69.24%；UPM 与 LLaDA 联合训练到 81.06%（$N=64$、150 iter、batch 32；表 4）。
- 块长消融：LLaDOU 在块长 8/32/256 下为 83.17/83.11/82.27，LLaDA 为 63.26/62.12/49.47（表 10）。
- Dream-7B 上 GSM8K 从 50.11% 升到 80.53%（附录 C.2.4）。

## 作者承认的局限

Limitations 明确写到：受训练数据与算力限制，数学和代码生成仍有提升空间，专有数据与更长序列训练还能继续提升；目前只在有可验证奖励的任务上验证，覆盖更一般的任务需要 reward model。

## 可支撑的论点

- 把解掩顺序作为可学习动作，比只优化 token 值更关键：仅训练 UPM 就把 GSM8K 从 47.27% 提到 69.24%（表 4）。
- 只用 15K 公共数学样本、16 张 H800，LLaDOU 的 GSM8K 88.1% 仍高于经过 SFT+RL 的 d1-LLaDA 82.1%，说明扩散 RL 的数据效率可以很高（表 2）。
- 本文认为，88.1% 是零样本协议下的自报结果，训练奖励与测试集同源（GSM8K 训练/测试同分布），不宜直接与使用专有数据的自回归模型横比（表 2）。

## 可引用图

- 图 1（`images/89b8610f6714d1436681eddd084d830274e7807493d93be55964a551e7051323.jpg`）：CoT 的纵向逐 token 生成与 DCoLT 的横向、多位置生成对比。
- 图 2（`images/2d22d15ec467b7548870667b92cbc0b771d4a432823bfa46f690607414ec1adb.jpg`）：LLaDOU 的 UPM 选解掩集合、再由 LLaDA 采 token 的两段式结构。

## 关联

扩展。它把 LLaDA 从 SFT 与采样扩展到 RL 后训练，属于主线上“推理能力”的扩展。
