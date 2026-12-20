# Nie et al. 2026 — Improved Large Language Diffusion Models

- 目录：`data/mineru/Nie_2026_Improved_Large_Language_Diffusion_Models`
- 发表处：arXiv:2606.25331（2026-06-24，cs.CL）
- 机构：中国人民大学高瓴人工智能学院、北京重点实验室、教育部工程中心、字节跳动 Seed
- 类型：方法/系统（从零预训练的 8B 掩码扩散语言模型）

## 问题

LLaDA 证明了双向掩码扩散在 8B 规模可以具备上下文学习与指令跟随，但成绩仍低于 Qwen2/2.5。问题是：把数据、模型配置、SFT 与推理流程都按大模型的做法重做之后，全双向扩散能否达到同量级自回归模型的水平。作者要给出一个可复现的改进配方，而不是只换一个模块。

## 方法

预训练目标保持式 1：$t\sim U[0,1]$，每个 token 以概率 $t$ 独立加掩码，只在掩码位置算交叉熵并乘 $1/t$。主干为 32 层、4096 维、32 个注意力头，改用 GQA（8 个 KV 头），输入输出 embedding 绑定，FFN 14,336，词表 155,136，序列长 8192；以 30% 概率把长序列切成两段，并用变长 FlashAttention 内核打包。SFT 不再只掩回复，而是把 prompt、回复与 EOS 拼成连续语料后对整段随机掩码，25B token 语料训 12 个 epoch。推理用变长块生成，遇到 EOS 停止；多项选择用置信度打分：从全掩码开始，每次只揭示 ground-truth 候选 token 中模型最有把握的位置，把各步对数概率求和（式 2）。

## 数据与规模

总参数 7.62B，非 embedding 参数 6.98B；预训练 12T token，SFT 25B token × 12 epoch。评测覆盖 MMLU、BBH、ARC-C、HellaSwag、GSM8K、MATH、HumanEval、MBPP，Instruct 另加 MMLU-Pro 与 MMLU-Redux。训练算力与 GPU 型号未报告。

## 主结果

- 表 2（Base）：MMLU 74.8（LLaDA 65.9），BBH 71.3（49.7，+21.6），ARC-C 60.8（45.9，+14.9），GSM8K 81.9（70.3），HumanEval 50.0（35.4），八项平均 63.9（51.1）；Qwen2.5 7B 平均 63.3。
- 表 3（Instruct）：MMLU 71.6（65.5），MATH 56.7（42.2，+14.5），HumanEval 65.9（49.4，+16.5），平均 67.1（54.5）；Qwen2.5 7B Instruct 平均 77.1。
- 表 4：置信度打分优于似然打分，PIQA 78.5 对 77.2，ARC-C 60.8 对 60.2，HellaSwag 76.6 对 74.3。
- 图 1：SFT epoch 从少到多，GSM8K、MATH、MMLU-Pro 总体继续上升；作者因算力只做到 12 epoch。

## 作者承认的局限

没有做强化学习对齐，作者认为这是 Instruct 仍落后于强自回归模型的部分原因；受算力限制只做到 8B，没有与自回归模型做完全匹配的对照，算力主要投到 12T 预训练；SFT 未超过 12 epoch；更大规模与 RL 留作未来工作。

## 可支撑的论点

- 把预训练扩到 12T、SFT 扩到 25B×12 后，8B 掩码扩散的 Base 八项平均 63.9，略高于表 2 中 Qwen2.5 7B 的 63.3，说明“双向扩散不能做大模型”不成立。
- Instruct 阶段仍以 67.1 对 77.1 落后，差距集中在 MATH 与 HumanEval，作者归因于缺少 RL 对齐（表 3、第 4 节）。
- 本文认为，表 2/3 中 LLaDA 与 Dream 的数字取自各自原论文，并非同条件复现；跨列比较只能看方向，不能把 +21.6 当作“和改进版只差这一项”的因果估计。

## 可引用图

- 图 1（`images/0f98b9d44da7ceb2c70585f67fe63b7395c6cc1f445e5644c386c267980d0f15.jpg`、`images/4db893170faf404b016429ea1e5ba36740f87e9db1895f1f11f6ddd1e45c417e.jpg`、`images/0a528d7e04a22b66cbdb9534c1a34e88f7549ada11d7e27dce8d3908e5220771.jpg`）：GSM8K、MATH、MMLU-Pro 随 SFT epoch 的变化。

## 关联

扩展/同期。它是 LLaDA 的直接放大与配方重做，属于主线上的“规模化节点”，不是新范式；后续 LLaDA 1.5、LLaDA-MoE 等可以把 iLLaDA 当作同量级对照。
