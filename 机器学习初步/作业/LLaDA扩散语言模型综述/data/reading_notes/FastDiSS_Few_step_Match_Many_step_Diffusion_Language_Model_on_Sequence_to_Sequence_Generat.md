# Nguyen-Cong et al. 2026 — FastDiSS: Few-step Match Many-step Diffusion Language Model on Sequence-to-Sequence Generation

- 目录：`data/mineru/FastDiSS_Few_step_Match_Many_step_Diffusion_Language_Model_on_Sequence_to_Sequence_Generat`
- 发表处：预印本（原文未标注会议）
- 机构：FPT Software AI Center、Aalborg University、FPT Quantum AI and Cyber Security Institute
- 类型：方法（连续隐空间文本扩散的训练框架）

## 问题

连续扩散语言模型靠自条件复用上一步预测纠错，但训练时用与当前步匹配的估计，推理时复用更粗一步的旧估计，分布不一致；步数越少偏差越大。训练后段还有损失平台：均匀噪声让大量 token 早已预测正确，梯度信息变少。

## 方法

两个组件都只改训练、不动采样。SCP 先构造额外破坏的输入 $z_t'=\alpha_t\lambda_t z_0+\sigma_t\sqrt{1+\gamma_t^2}\epsilon_t$（式 7），用其去噪输出作自条件，模拟推理时旧估计不可靠的情形；$\lambda_t,\gamma_t$ 按时间线性变化。MANS 把预测映射到最近 token 嵌入，与真值相同即视为高置信，将该 token 的有效时间步放大为 $\beta(n)\cdot t$（式 10），并在里程碑处把 $\beta$ 从 2 升到 3、4，迫使模型在高噪声下学“容易词”。

## 数据与规模

骨干为 6 层编码器加 6 层解码器的 Transformer-base，扩散嵌入维 128，4×H100，WMT/Gigaword 约 8.5 小时。评测 IWSLT14、WMT14、WMT16、Gigaword、QQP、Wiki-Auto；参数量未报告。

## 主结果

- IWSLT14 De-En 换成“正确”自条件，5 步 BLEU 从 27.85 升到 29.70；1000 步时 30.12 对 30.23。表 1。
- MBR=10、NFE=5：IWSLT14 De-En 32.46、WMT14 De-En 29.54、WMT16 En-Ro 30.88；同表自回归 Transformer 为 33.61，DiffuSeq 用 2000 步只有 29.43。表 2。
- 消融（IWSLT14 De-En）：基线 5 步 27.98 / 20 步 29.78，加 SCP 29.64 / 30.36，加 MANS 30.77 / 31.49，合用 31.17 / 31.66，差距从 1.80 降到 0.49。表 4。
- 外推到离散 MDLM：NFE=2 生成困惑度从 3178.74 降到 2873.67，NFE=1000 从 55.23 降到 45.21。表 8。

## 作者承认的局限

Limitation 两条：方法目标是让训练对齐推理，效果受上一步自条件预测质量限制，反过来提升预测精度可能收益更大；噪声缩放依赖每阶段预设数值，前一阶段训练不足时可能非最优。

## 可支撑的论点

- 少步扩散的主要误差来自训练-推理的自条件不匹配，把它当训练正则即可将 5 步拉到接近 20 步（表 1、表 4）。
- SCP 可迁移到离散掩码扩散，做法等价于训练时提高掩码率（4.4 节、表 8）。
- 本文认为，表 2 的“400×”是与 DiffuSeq 的 2000 步比，对 20 步的 Difformer 只有约 4×。

## 可引用图

- 图 1（`images/ad05febc7f7a694517160b28e54b90abaaa397a2cde9573d394974ec5440f4f9.jpg`）：SCP 与 MANS 在训练流程中的位置。
- 图 2（`images/3a017ad10d68ccd3e1d4ad3261d11ff1391b1805c9b7350d7fa69cf86cb5fe3c.jpg`）：固定倍率与线性升倍率下的损失、BLEU 曲线，展示损失饱和被打破。
- 图 5（`images/b5421ad271ce240b1a3d964e3765e4d5d5281bb10f5a4531be22b48b45abf8f2.jpg`）：BLEU 随 NFE 的变化，3 步即超过 20 步基线。

## 关联

同期。属连续隐空间扩散一支，把“少步退化”从采样问题改写成训练问题，与置信度重掩码、KV 缓存加速互补。
