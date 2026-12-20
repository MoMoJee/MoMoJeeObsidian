# Xue et al. 2024 — Auffusion: Leveraging the Power of Diffusion and Large Language Models for Text-to-Audio Generation

- 目录：`data/mineru/Auffusion_Leveraging_the_Power_of_Diffusion_and_Large_Language_Models_for_Text_to_Audio_Ge`
- 发表处：未标注（预印本）
- 机构：北京邮电大学
- 类型：应用（文本到音频生成系统）

## 问题

文本到音频（TTA）系统要么依赖大规模数据从头训练，要么只优化整体音质，细粒度文本-音频对齐缺少评估手段。CLIP、CLAP、FlanT5 三类文本编码器在 TTA 中各有主张，却没有统一的消融。作者把预训练文生图潜扩散模型的生成能力和跨模态对齐迁移到音频。

## 方法

音频先转成 mel 谱，用全数据集统计量归一化后复制为三通道图像，经 SD v1.5 的 VAE 编码到潜空间。U-Net 在潜空间做扩散，以噪声 MSE 为损失（式 1），文本序列通过交叉注意力注入（式 6–8），因此注意力图可以还原成二维图检查对齐。文本侧并联 CLAP 与 FlanT5，训练时独立随机丢弃，全丢时做无条件分支，供 classifier-free guidance 使用（丢弃率 10%，式 9）。推理从高斯噪声开始，VAE 解码回 mel 谱，再由自训 HiFi-GAN 还原波形。四个特征空间往返，避免了 Riffusion 的量化精度损失。

## 数据与规模

0.4M 音频-文本对、约 2K 小时（表 4：402K 样本，处理后 1990 小时）。模型 1.1B，其中 U-Net 860M；单张 A6000 训练 48 小时，100K 步，batch 20。评测集为 AudioCaps 与 Clotho，指标 FD、FAD、KL、IS、CLAP，主观评分 5 人。

## 主结果

- AudioCaps 上，仅用 145 小时 AC 数据训练的 Auffusion 得 FD 21.99、FAD 1.63、KL 1.36、IS 10.57、CLAP 55.3%，Tango 为 24.82/1.77/1.43/7.20/55.0%（表 1）。
- Clotho 零样本为 25.64/2.35/2.59/9.01/48.2%，与在约 60 倍数据上训练的基线接近（表 1）。
- 主观 OVL 69.36、REL 70.25；多事件 ACC 73.9%，Tango-Full 69.6%，人工标注上限 84.6%（表 3）。
- 编码器消融中 CLAP 的 FAD 1.57、CLAP 58.3% 最好；CLAP+FlanT5 的 KL 1.32、IS 10.34 综合最好（表 2）。注意力图显示 CLAP 对各词关注几乎相同，多事件分离差（图 2）。

## 作者承认的局限

未单列 Limitations。4.3 节指出 CLAP 分数只反映全局特征，无法评价多事件细粒度对齐；附录 C 说明推理步数与引导系数要在 FD/FAD 与 IS/CLAP 之间折中，最终取 100 步、7.5。

## 可支撑的论点

- 预训练文生图 LDM 的图文对齐可以迁移到 mel 谱，使 145 小时数据训练的模型在 AudioCaps 上超过数据更多的基线（表 1）。
- 本文认为，表 2 的 CLAP 高分与表 3 的多事件 ACC 排序不一致，说明只用 CLAP 分数评价 TTA 对齐会高估全局编码器。

## 可引用图

- 图 1（`images/56dc71b3a32aa4fdbfd8c2ef7bded5eb618e5ecf432f863dee17c1d7c3dbc3d3.jpg`）：音频、频谱、像素、潜空间四段转换，以及 U-Net 由文生图模型初始化。
- 图 2（`images/466fb788c37220c13f0ab8a0a6122124e06711473a23a9f43fac2be535a27f9f.jpg`）：不同文本编码器的交叉注意力图，可说明 CLAP 的全局注意力。

## 关联

应用。把连续潜扩散和 LLM 文本编码器用于文本到音频，与 LLaDA 的离散掩码扩散主线没有直接继承，属于“扩散＋语言模型”的跨模态旁支。
