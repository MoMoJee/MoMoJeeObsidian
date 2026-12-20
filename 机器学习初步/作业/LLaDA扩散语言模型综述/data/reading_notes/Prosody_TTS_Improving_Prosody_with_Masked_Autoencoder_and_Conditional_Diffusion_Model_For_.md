# Huang et al. 2023 — Prosody-TTS: Improving Prosody with Masked Autoencoder and Conditional Diffusion Model for Expressive Text-to-Speech

- 目录：`data/mineru/Prosody_TTS_Improving_Prosody_with_Masked_Autoencoder_and_Conditional_Diffusion_Model_For_`
- 发表处：未报告（正文采用 ACL 模板与 ACL 2023 责任清单）
- 机构：浙江大学、腾讯 AI Lab
- 类型：应用（语音合成）

## 问题

表现力语音合成卡在两处。韵律稀疏，用音高、能量等局部特征监督会带入信号处理误差，用变分隐变量又需要语音-文本平行数据；多数系统还用 MSE 回归并把隐空间当单峰分布，预测模糊、过度平滑。

## 方法

两阶段。先预训练 Prosody-MAE：XLSR-53 提供语言内容，其第一层特征提供说话人，韵律编码器把梅尔谱打成 patch 并遮挡 70%，解码器相加三路后重建；损失为重建 MSE、InfoNCE 对比损失与帧级音高/能量各 256 类的交叉熵。再在韵律隐空间训练潜扩散模型，以音素与说话人为条件，WaveNet 去噪（式 1）；隐变量经 VQ（码本 1000）正则后送入扩散解码器生成梅尔谱，HiFi-GAN 还原波形。

## 数据与规模

预训练用 LibriSpeech 960 小时无标签语音，8 张 V100、约 5 天、40 万次迭代。TTS 在 LJSpeech（约 24 小时、单女声）与 LibriTTS（300 小时、多说话人）各 20 万步，4 张 V100。模型 53M 参数（表 5）。

## 主结果

- LJSpeech 上 MOS-Q 4.03、MOS-P 4.10、MCD 3.52、NDB 30；LibriTTS 上 4.09、4.12、3.39、52（表 1）。
- 与经声码器往返的 GT(voc.) MOS-P 4.31 相比，LJSpeech 差 0.21、LibriTTS 差 0.23（表 1）。
- AXY 偏好：对 FastSpeech 2 有 69% 听者选本系统，对 YourTTS 为 59%（表 3）。
- 消融：去掉潜扩散改回回归，CMOS-P 为 −0.11；去掉 VQ，CMOS-Q 为 −0.08；改用局部韵律特征，CMOS-P 为 −0.12（表 4c）。

## 作者承认的局限

扩散需多步迭代精炼；潜扩散计算开销较大；训练数据减少时性能会退化。

## 可支撑的论点

- 掩码自监督预训练可替代显式 F0/能量回归获得韵律表征，且不依赖转写文本（表 4a、表 6c）。
- 本文认为，这里的 masked autoencoder 是语音表征预训练，不是文本掩码扩散，与 LLaDA 只是方法论上的远亲；NDB 从 FastSpeech 2 的 45 降到 30 说明多样性改善，MOS 仍低于真人录音。

## 可引用图

- 图 1（`images/534f114fbde56f51a37a6f3254331eccb2d62cf6cec35d5506e5e21ad2486575.jpg`）：预训练、TTS 训练、推理三段流程，说明自监督韵律编码与潜扩散的分工。
- 图 2（`images/ceaebeef61190b8e36b884601ed51740113d87a38254bc5c98e103c220c5c74e.jpg` 等 4 张：`aba3f3f4b5e205e9e08376398fb04ea3a0825536aac2643920e8a151060c097d`、`bbe93bfe7df53ae1f1b6704ffd122db8da00dfd09ed861b0dc519e77edae6890`、`d21716834893346ce1dc560a01fec9a06c1b94b36a5fc97a965b1773e5a0986f`）：生成梅尔谱与基频轨迹对比，展示韵律起伏。

## 关联

应用旁支（语音），不属 LLaDA 主线，可作为“掩码建模 + 扩散在连续信号上先成熟”的背景。
