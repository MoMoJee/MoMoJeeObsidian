# Gong et al. 2024 — DiffuSeq-v2: Bridging Discrete and Continuous Text Spaces for Accelerated Seq2Seq Diffusion

- 目录：`data/mineru/DiffuSeq_v2_Bridging_Discrete_and_Continuous_Text_Spaces_for_Accelerated_Seq2Seq_Diffusion`
- 发表处：EMNLP 2024
- 机构：香港大学、上海人工智能实验室
- 类型：方法（连续扩散的训练与采样加速）

## 问题

连续文本扩散训练收敛慢、采样慢，还常靠 MBR 多次采样，时间翻倍。训练时不做 clamp、采样时做 clamp，又造成训练与采样不一致。作者要在不改任务形式的前提下，同时压缩训练和采样成本，并去掉 MBR。

## 方法

在 DiffuSeq 的 partial noising 上加一个可学习的 soft absorbing state $m$（与词嵌入同维）：按 Bernoulli$(\beta_t\gamma)$ 把目标段某 token 的表示整体替换为 $m$（式 2），与高斯噪声一起被联合去噪；γ 默认 0.5。损失形式与 DiffuSeq 相同，只把 $z_t$ 换成加了离散噪声的 $\hat z_t$（式 3）。采样用二阶 DPM-solver++ 解扩散 ODE（式 4），步长可压到 10 或 2，且不再需要 clamp。作者强调离散噪声在训练与采样两端保持一致，这是能跳步的前提。

## 数据与规模

QQP 复述数据集；2×A100 80G、FP16、batch 425；参数量与总 GPU 时未报告。

## 主结果

- 表 1：原采样（2000 步）BLEU 0.2411、R-L 0.5930，DiffuSeq MBR=10 为 0.2413/0.5880；step=10 为 0.2210/0.5732，step=2 为 0.2115/0.5651。
- 表 1：速度 1.07 it/s（原版）到 406.5 it/s（step=2），DiffuSeq 为 0.51 it/s，约 800 倍；相对 DiffuSeq(MBR=1) 的 BLEU 提升 12.3%。
- §4.3：FP16 把训练从 28 h 降到 11 h（2.5 倍）；联合去噪使收敛至少快 1.75 倍，总算力节省 4 倍以上。
- 表 2：去掉 clamp 后 BLEU 只降 0.5%，DiffuSeq 降 3.4%；采样时不加离散噪声则降 14.9%。

## 作者承认的局限

不做长度预测，靠 [PAD] 自动定长，生成时更吃显存；只在 QQP 上验证，未测机器翻译与摘要；未探索模型规模扩展。

## 可支撑的论点

- 在连续扩散里混入离散吸收态，可把训练与采样对齐，使 2 步采样的质量接近 2000 步，且快约 800 倍（表 1）。
- 本文认为，step=2 的 BLEU 0.2115 已高于 DiffuSeq(MBR=1) 的 0.1884，说明“扩散必须多步加 MBR”并非固有约束。

## 可引用图

- 图 1（`images/f405e7438ed894d7213b59e584db16e607542cd131fb6bbd69a725b1532b5f4b.jpg`）：训练与采样两端加入同一种离散噪声的对照。
- 图 3（`images/68be09373e5d9f5d81f474e3162e0d81b3c551c60640036541d83b02818a7e74.jpg`）：不同采样步数下 DPM-solver 的速度与质量曲线。

## 关联

扩展。DiffuSeq 的加速版；其“吸收态加 ODE 少步采样”与后来掩码扩散的少步采样问题同源，但仍工作在连续空间。
