# Yang et al. — ρ-EOS: Training-free Bidirectional Variable-Length Control for Masked Diffusion LLMs

- 目录：`data/mineru/texttt_EOS_Training_free_Bidirectional_Variable_Length_Control_for_Masked_Diffusion_LLMs`
- 发表处：未报告（预印本，正文未标年份）
- 机构：未报告
- 类型：方法（推理期长度控制）

## 问题

掩码扩散语言模型推理时必须预先指定输出长度：短了没有足够空间推理，长了大量 token 空转，有效 token 比例很低。DAEDAL 用两阶段做法，先按 EOS 置信度扩展、再在去噪中插入 MASK，只能单向变长，还额外引入延迟。

## 方法

作者观察去噪中“隐式 token”（对仍是 MASK 的位置做 argmax）的 EOS 占比，定义隐式 EOS 密度 $\rho_{\mathrm{EOS}}$ 为隐式 EOS 数除以剩余 MASK 数（式 5）。密度低于 $\rho_{\mathrm{low}}$ 说明空间不足，追加 MASK；高于 $\rho_{\mathrm{high}}$ 说明冗余，截掉尾部 MASK；落在区间内只去噪（式 6、式 7）。调整与解码在同一循环内完成，不需要训练或额外阶段；扩展幅度可用常数或分段函数。

## 数据与规模

LLaDA-Instruct-8B 与 LLaDA-1.5-8B；GSM8K、MATH500、MBPP、HumanEval；初始长度 64（另有 128–1024 的鲁棒性实验），batch size 8，每实验重复 3 次取均值；未用缓存或额外加速。训练规模未报告。

## 主结果

- 表 1（LLaDA-Instruct-8B，$L_{\mathrm{init}}=64$，非对称阈值）：GSM8K 准确率 84.2，固定长度 1024 为 83.9；有效 token 比例 70.0% 对 27.6%；运行时间 823 秒对 8238 秒。
- 表 1：MATH500 准确率 40.6，固定 1024 为 40.4；有效 token 比例 81.9% 对 57.2%。
- 表 2（LLaDA-1.5-8B）：GSM8K 84.5 对 83.9，运行时间 990 秒对 8450 秒。
- 表 4：阈值 [0.4, 0.8] 时 GSM8K 84.2，[0.4, 0.6] 时 81.7，说明非对称阈值收益来自初始长度偏短这一先验。
- 表 6：单阶段下用 EOS 密度做长度信号 GSM8K 84.2，改用 EOS 置信度只有 73.7。

## 作者承认的局限

未单列。正文承认阈值需按初始长度调整：初始 64 适合宽松下界、较紧上界，初始更长时未必需要；未讨论数学与代码之外的任务。

## 可支撑的论点

- 掩码扩散模型训练时把 padding EOS 当作回复的一部分，内部已编码“长度是否足够”，密度只是把该信号读出（附录 A.1）。
- 固定长度的最高分常伴随极低 token 利用率；单阶段双向调整可在不掉点的情况下把该比例从约 28% 提到 70%（表 1）。

## 可引用图

- 图 1（`images/b3ffd4502483d12bb38bd798d0944db5322aaec85ee929f00031d42ba68892f8.jpg` 等三张）：密度定义与 GSM8K、MBPP 上的演化趋势。
- 图 2（`images/1953662d68686b643262034b3cf7bb508adfa621a5d892c886d5d22e922fcfad.jpg`）：标准去噪、DAEDAL 与 ρ-EOS 的流程对比。
- 图 6（`images/72401aa107bf009aaea33f4f82ef11d47769faa8d06384b4dc4d2bff294bf3d1.jpg`）：不同初始长度下密度收敛到平衡区间。

## 关联

扩展。直接针对 LLaDA“长度需预设”的结构性限制，属推理期改造，与训练侧的 LLaDA 1.5、LLaDA-MoE 互补。
