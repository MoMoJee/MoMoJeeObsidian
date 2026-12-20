# Zhao et al. 2025 — d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning

- 目录：`data/mineru/d1_Scaling_Reasoning_in_Diffusion_Large_Language_Models_via_Reinforcement_Learning`
- 发表处：arXiv 预印本（PDF 未标注会议）
- 机构：UCLA、Meta AI
- 类型：方法（掩码扩散模型的强化学习后训练）

## 问题

RL 提升推理的能力主要在自回归模型上验证，掩码扩散大模型没做过 RL 后训练。直接套 GRPO 卡在似然：它需要 token 与序列 log-prob，掩码扩散没有链式分解，LLaDA 的蒙特卡洛估计又要 128 次前向，太贵。

## 方法

两阶段：先在 s1k 的 1000 条推理轨迹上做掩码 SFT，再跑 diffu-GRPO。序列概率用平均场近似拆成各 token 概率之积；token 概率用单步解掩码估计：把 prompt 的 token 以 $p_{\mathrm{mask}}$ 随机掩掉得到 $q'$，completion 全掩码，前向一次读出各位置对原 token 的概率。奖励由格式分与正确性分组成，优势用组内奖励减均值，不做标准差归一化。每次梯度更新重新掩码 prompt，作为扰动正则，使内层更新次数 $\mu$ 可调大，减少在线生成轮数。

## 数据与规模

基座 LLaDA-8B-Instruct。SFT：s1k，20 个 epoch，序列 4096，2460 步，LoRA $r=128$、$\alpha=256$，2×A6000。RL：8×A100-80G，序列 256，每卡 batch 6、梯度累积 2，4-bit 量化，学习率 $3\times10^{-6}$；四个任务分别训练 7700、6600、5000、3800 步。评测为 0-shot 贪心，长度 128/256/512。

## 主结果

- GSM8K 512：d1 82.1，基座 78.2；MATH500 512：40.2 对 36.2；Countdown 512：42.2 对 16.0；Sudoku 256：16.7 对 6.7。表 1。
- 相对基座，d1 在 GSM8K 提高 3.9、MATH500 提高 4.0、Countdown 提高 26.2、Sudoku 提高 10.0（按表 1 差值）。第 4.2 节。
- 只用 diffu-GRPO 在全部 12 个设置上超过基座，SFT 只在 7 个设置上超过基座；d1 在 12 个设置中 11 个超过纯 diffu-GRPO。表 1、第 4.2 节。
- 编码：HumanEval 256 从 35.3 升到 39.0，512 从 37.8 降到 34.8；MBPP 256 从 41.2 升到 45.5。表 3。

## 作者承认的局限

固定生成长度可能限制模型寻找更短或更长的推理路径；RL 后没有明显的思维链长度增长；扩展需更长在线生成，但扩散采样慢，当前不可行；s1k 不含代码，不适合编码 SFT。

## 可支撑的论点

- 本文认为，掩码扩散可用单步 log-prob 接进 GRPO；规划类收益最大（Countdown +26.2），数学类较小（+3.9、+4.0）。表 1。
- 本文认为，这说明 RL 主要补搜索与约束满足，不是补预训练知识；作者用“数学任务已饱和”解释，但没有直接测量饱和度，引用时应保留这层区别。

## 可引用图

- 图 2（`images/8be79dac018f9549845c55d84dba0c5c4d25aacd0f8cd9ee655b3c1f6ddb34f0.jpg`）：三段流程：生成、单步估计、随机掩码。
- 图 3（`images/db7100bb6370ec1248f3b150cf04a2ff11f3a4bebcbcf00e50989b0d9a6e9c25.jpg`）：与同规模 dLLM/AR 的 GSM8K、MATH500 对比。

## 关联

扩展。它把 LLaDA 从预训练/SFT 推到 RL 后训练，是“扩散模型也能做 reasoning RL”的关键节点；作者称单步似然估计可推广到 PPO 或 REINFORCE。
