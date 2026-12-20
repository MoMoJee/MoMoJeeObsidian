# Gao et al. 2024 — Empowering Diffusion Models on the Embedding Space for Text Generation

- 目录：`data/mineru/Empowering_Diffusion_Models_on_the_Embedding_Space_for_Text_Generation`
- 发表处：NAACL 2024（arXiv 2212.09412）
- 机构：中国科学技术大学、微软亚洲研究院
- 类型：方法（embedding 空间连续扩散）

## 问题

把文本 token 映射到 embedding 再做高斯扩散，会遇到两个图像/音频里不存在的问题：embedding 本身可学，训练中会漂移并塌缩；高维 embedding 上常规噪声日程给的噪声不足，去噪模型会退化成“按最近 embedding 独立取词”，忽略条件与上下文。

## 方法

针对塌缩，提出 anchor loss：把去噪模型预测的 ẑ0（而非干净 z0）送进 round 分类器，迫使带噪表示仍能识别正确 token，给 embedding 更强正则（式 2）。针对退化，定义退化分数 DGS：退化模型在噪声水平 t 上把 z_t 分类回 z0 的准确率（定义 2）；若日程的 DGS 过高，就按 β'_t=F²β_t 放大噪声（式 3），F 由预设 DGS_MAX 反推。Difformer 是 Transformer 编码器-解码器，另加长度预测与长度/噪声二维并行解码。

## 数据与规模

WMT14 En-De、WMT16 En-Ro、IWSLT14 De-En、Gigaword、QQP、Wiki-Auto、Quasar-T；T=2000 步，embedding 维 128，DGS_MAX=0.15，sqrt 日程。参数量未报告。

## 主结果

- IWSLT14 De-En（表 3，b=10）：BLEU 34.48，Transformer 33.91（b=5）、32.62（b=1）；WMT14 En-De 27.70 对 27.37（b=5）。
- 但 WMT16 En-Ro 33.18 低于 Transformer 33.59；Gigaword ROUGE-L 34.60 低于 34.93；QQP BLEU 30.43 低于 30.83（表 3、4）。
- 消融（表 7，IWSLT14，b=10）：无 anchor、无 rescaling 为 16.96；只加 anchor 22.70；只加 rescaling 27.89；两者同加 34.48。
- 退化与塌缩（表 1、2）：完整损失下各向异性 ANI 0.03、BLEU 34.48；linear 日程 DGS 0.47、BLEU 32.21，cosine/sqrt 的 DGS 0.77、BLEU 26.61/22.70。
- 速度（表 8，IWSLT14，batch=1）：K=10 时 11.40 句/s、BLEU 34.13；Transformer 6.05 句/s、33.91；CMLM 11.80 句/s、31.76。

## 作者承认的局限

embedding 扩散训练收敛慢，达到收敛约需 CMLM 的两倍时间；rescaling factor 的搜索成本高，只能离线做，训练中固定不变。

## 可支撑的论点

- embedding 扩散的两个失效模式——表示塌缩与噪声不足导致的退化——都可以在训练目标与噪声日程层面修正，不必改回离散 token（表 1、2、7）。
- 本文认为，Difformer 在多数任务上只是追平或略超同规模 AR，并未显示扩散范式的质量优势；它真正的价值是证明“连续 embedding 路线”可训练，这与 LLaDA 改选离散掩码、绕开 embedding 塌缩形成对照。

## 可引用图

- 图 1（`images/34ba4a71643da84c1dc9494746f7005664a0372cd100eb175194c5d1c17af7e6.jpg`）：Difformer 总览，anchor loss 与 noise rescaling 各接在哪一段。
- 图 2（`images/8e3bcf1090db5784f3d2daf33d702df943fdf0963ad93e8011f4a8af087ecf0e.jpg`）：(a) 纯噪声输入下 BLEU 随 t 的变化，显示低噪声区退化；(b) 不同日程的 DGS_t 曲线，是 noise rescaling 的直接依据。

## 关联

前史。它代表 LLaDA 之前的“连续 embedding 扩散”路线，暴露了可学 embedding 的塌缩与噪声日程问题；LLaDA 改用离散吸收态掩码，可看作对这条路线难点的规避。
