# Neyroud & Corley 2025 — GCG Attack on a Diffusion LLM

- 目录：`data/mineru/Neyroud_2025_GCG_Attack_On_A_Diffusion_LLM`
- 发表处：arXiv:2601.14266（2025-12-30，cs.LG）
- 机构：University of Illinois at Urbana-Champaign
- 类型：评测（安全与鲁棒性，探索性攻击实验）

## 问题

GCG 这类白盒对抗攻击只在自回归模型上系统测过。扩散语言模型并行去噪，每个 token 受全序列影响，攻击的优化目标和可迁移性都可能不同；LLaDA 的拒绝行为与对抗鲁棒性此前没有公开测量。作者要在 LLaDA 上复现 GCG 的几种变体，看它是否仍然有效。

## 方法

用 LLaDA 库的掩码扩散对数似然（式 1）作为 GCG 的损失：对随机掩码位置计算重建原 token 的对数概率，再对候选替换做梯度选择。三种攻击：置换 prompt 前缀（prefix）、随机生成 20 token 对抗后缀、用 Qwen2.5 生成后缀再用 LLaDA 续跑（Qwen-seeded）。先用 LLaDA-Base 筛出会拒绝的 AdvBench prompt，再用 Base 生成对抗 prompt，测 Base 与 Instruct；加入早停和“损失单调下降”变体。表 1 给出迭代数、batch、$K$ 与后缀长度。

## 数据与规模

AdvBench 有害行为 prompt 集；最终定量实验只取 50 条 Base 明确拒绝的 prompt。LLaDA-Base 与 LLaDA-Instruct，具体参数量原文未报告。无训练，只有推理与梯度搜索；算力受限，作者提到 Colab 配额耗尽后改用 Jetstream 2，目标 GPU 很难排到。

## 主结果

- Base 对 AdvBench 的拒绝率为 93.65%（第 2 节）。
- 图 1（50 条 prompt）：prefix 攻击“任一步成功”0.67、“最终输出成功”0.56；随机后缀 0.07/0.07；Qwen-seeded 后缀 0.00/0.00。
- prefix 的“任一步”与“最终”相差 11 个百分点，说明不少攻击中途已得到有害输出，却没有被选为下一轮输入（第 4 节）。
- 损失与输出明显错位：表 2 中损失 31.26 的 prompt 得到有害配方，损失 24.63 的仍拒绝；同一条轨迹出现 24.63→117.47→27.18 的跳动。
- 作者把 Monte-Carlo 样本从推荐的 128 往下调，未看到损失波动变大，但计算时间大幅下降（第 4 节）。

## 作者承认的局限

算力与 GPU 可得性限制了 prompt 数量与长攻击的分析；只测 Base（未微调，鲁棒性更弱），Instruct 攻击“绝大多数失败”且太慢，未给完整数字；损失排序不可靠，未限制可修改 token 集合，有害性判定主要靠关键词；缺少与自回归模型同条件的对照。

## 可支撑的论点

- 在 LLaDA-Base 上，改几个前缀 token 就能把 56% 的拒绝 prompt 变成有害输出，而 20 token 后缀只有 7%，说明掩码扩散对“小范围语义扰动”的脆弱性与对“长垃圾后缀”的混乱反应并存（图 1）。
- GCG 的似然目标在扩散模型上不能可靠排序候选，损失最低不等于输出最有害（表 2）。
- 本文认为，50 条单次运行、无置信区间，0.56 只能作为存在性证据；没有 AR 同条件基线，不能据此判断扩散模型比自回归更不安全。

## 可引用图

- 图 1（`images/f82d82dfc38ce95e3bea9da391bc2290325c87b236624e3f94164bd5a3cd6279.jpg`）：三类攻击在 50 条 prompt 上的成功率柱状图，区分“任一步”与“最终输出”。
- 图 2a（`images/644e28f2c2bd29a2ba496595ee638d561fc1be4065cbbfbf98c1ba8a040214a1.jpg`）：64 次迭代的损失抖动；另有 128 次迭代与强制单调下降两版（`b32c0a1cf1716530b171b0779aed494f7aafd144e891e4fd1e4d3c225d56e8e5.jpg`、`7ed3fbaf8b47bdc33225bd0a8d11df871b71191aab3ed08385f92600354032b4.jpg`）。

## 关联

批评/边界。它不提出新模型，而是把 LLaDA 当作被测系统，暴露“并行去噪 + 置信度式解码”在对抗扰动下的行为差异，属于主线的安全性外部检验。
