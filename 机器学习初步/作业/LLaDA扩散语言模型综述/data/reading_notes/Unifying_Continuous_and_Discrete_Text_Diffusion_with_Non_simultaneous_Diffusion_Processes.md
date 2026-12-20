# Li et al. 2025 — Unifying Continuous and Discrete Text Diffusion with Non-simultaneous Diffusion Processes

- 目录：`data/mineru/Unifying_Continuous_and_Discrete_Text_Diffusion_with_Non_simultaneous_Diffusion_Processes`
- 发表处：预印本（原文未标注会议；PDF 生成于 2025-07）
- 机构：中国科学技术大学计算机学院、认知智能全国重点实验室
- 类型：方法

## 问题

离散扩散逐 token 独立加噪，粒度粗；连续扩散细粒度，却在句级统一加噪，句内 token 噪声相同。作者认为模型因此无法用较干净的 token 指导较脏 token 的恢复，反向过程也照搬前向，忽略各位置去噪难度。

## 方法

把时间拆成外生时间 $t$（整句进度）与内生时间 $\tau$（单 token 进度）。$\tau_t$ 由 Poisson 过程给出，再用 Clip 与方差重标定，避免 $s_{\max}$ 增大后各 token 的 $\tau$ 趋同。反向过程加时间预测器，从去噪结果与条件句估计下一步 $\tau$；训练标签由每个 token 的损失排名经 Poisson ICDF 反变换得到。总损失为嵌入 MSE、$\tau$ 交叉熵与 anchor 损失之和。推理用贝叶斯优化按验证集 BLEU 调外生时间表，配 2D 并行解码与 MBR。

## 数据与规模

WMT14 En-De 4.5M、WMT16 En-Ro 608K、IWSLT14 De-En 160K、QQP 145K、Wiki-Auto 678K、Quasar-T 117K 句对。模型 $d_{model}$ 512 或 768，6 层编码器、6 层解码器，时间预测器 1–3 层；参数未报告。RTX 3090 训练，WMT14 约 505.88 GPU 小时（附录 D.1）；推理 10–20 步。

## 主结果

- IWSLT14 De-En，beam=10，20 步：33.14，Difformer 32.09；WMT14 25.28 对 23.80；WMT16 32.31 对 30.93（表 1）。
- beam=1：IWSLT 32.39、WMT14 24.41、WMT16 30.87，高于同表 Difformer 的 30.94/22.32/30.74（表 1）。
- 消融：32.09→32.75（加 Poisson）→32.97（加时间预测器）→33.14（加优化时间表），共 +1.05 BLEU（表 5，IWSLT，beam=10）。
- QQP 31.32、Quasar-T 20.03、Wiki-Auto 41.86（表 3，beam=10，10 步）。
- LLM 评分：QQP 语义忠实 87.42 高于 Transformer 的 83.93，流畅度 91.87 低于 94.64，措辞多样性 45.83 低于 54.55（表 4）。

## 作者承认的局限

Limitations 写：外生时间表优化需额外采样，作者称相对训练时间可忽略；时间预测器增加少量参数。任务限于机器翻译、释义、简化、问句生成等 Seq2Seq 条件生成。

## 可支撑的论点

- 离散扩散可写成双时间框架下 $\tau\in\{0,1\}$ 的特例，连续扩散是 $\tau=t$ 的特例，二者并非两套无关方法（第 3.1 节）。
- token 级异步噪声在 BLEU 上有稳定收益，但流畅度与多样性未同步提高（表 4）。本文认为，表 1 含作者复现的基线，且 MBR 与时间表优化都用了验证集，跨论文比较应注明这些条件。

## 可引用图

- 图 1（`images/2fed9683733614bd784d6907a2f3ae13255c7d1a67901ff835807fc4069dc222.jpg`、`images/d24a4324694d0262c5be789de4a4c793cf2c12c9a98a927db5d623d9f424cdb8.jpg`、`images/d02765a26da99f86bf406f2f629b0e24d6d811882652a6e5fcefccc256eb44d3.jpg`）：三种加噪范式对比。
- 图 2（`images/bfb28c8d883d68653d5392da87fe1a142b4807c4be25e72253346ed0933a4f49.jpg`）：编码器—解码器与时间预测器结构。

## 关联

前史。它处理的是 LLaDA 之前就已存在的连续/离散文本扩散之争，不以 LLaDA 为对象；LLaDA 的纯掩码扩散可看作该框架中 $\tau$ 取二值的极端情形。
