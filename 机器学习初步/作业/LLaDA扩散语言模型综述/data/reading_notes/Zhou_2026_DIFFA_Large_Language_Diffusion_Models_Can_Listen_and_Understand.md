# Zhou et al. 2026 — DIFFA: Large Language Diffusion Models Can Listen and Understand

- 目录：`data/mineru/Zhou_2026_DIFFA_Large_Language_Diffusion_Models_Can_Listen_and_Understand`
- 发表处：arXiv:2507.18452（正文标注为扩展版，未注明会议）
- 机构：南开大学计算机学院、中国电信 TeleAI 人工智能研究院
- 类型：应用（语音理解）

## 问题

语音大模型基本走两条路：语音编码器接 AR 语言模型，或把语音离散成 token 再按 AR 训练。两条路都继承 AR 的曝光偏差、串行慢、难以双向条件建模。扩散语言模型在文本和视觉上已被验证（LLaDA、LLaDA-V），音频模态仍是空白。作者要检验：冻结的扩散语言模型能否只靠轻量适配器做语音理解。

## 方法

输入为音频 $a_0$、文本提示 $p_0$、目标回复 $r_0$。冻结 Whisper-small 编码器提取帧级特征，经两个适配器注入冻结的 LLaDA-8B-Instruct：语义适配器是 2 层卷积（下采样 4）加 2 层线性投影，把 50 Hz 压到 12.5 Hz；声学适配器是 2 层 Q-former、64 个可训练 query，从编码器中间层取底层声学线索。两路输出拼接后作为前缀 token。训练分两段：先在 LibriSpeech 上用 ASR 目标对齐语义适配器，再在合成指令数据上联合训两个适配器；音频与提示 token 始终不掩码，只对回复按 $t$ 独立加掩码，损失为带 $1/t$ 的掩码交叉熵（式 3）。推理从全掩码开始，每步取 argmax，再按 $\lceil s/t\rceil$ 比例把最低置信位置重新掩码，块内并行、块间左到右。

## 数据与规模

Stage 1 用 960 小时 LibriSpeech；Stage 2 用 5 个开源语料合成的 96,874 条、127.01 小时数据（VCTK、Accentdb、IEMOCAP、dailytalk、VoxCeleb1），覆盖性别、年龄、口音、情绪、音高、音量、语速、时长、意图、转写 10 个属性。可训练参数：语义适配器 14.4M、声学适配器 22.3M；Whisper-small 88.2M、LLaDA-8B 全部冻结。4 张 A800 80GB，合计约 72 A800 GPU 小时。

## 主结果

- 表 2（MMSU）：平均 56.04，感知 40.28、推理 72.92；Gemini-1.5-Pro 60.68，Qwen2-Audio-Instruct 53.27，Gemini-2.0-Flash 51.03。
- 表 3（MMAU，Test-mini）：平均 49.71，其中语音 59.46、声音 46.25、音乐 43.41；GPT-4o mini Audio 53.01、Gemini Pro v1.5 52.97、SALMONN 34.90。
- 表 4（VoiceBench）：SD-QA 34.45、OBQA 35.60、IFEval 26.56、AdvBench 76.54；IFEval 远低于 Kimi-Audio 的 61.10。
- 表 5：同一 LLaMA3 指令数据下，双适配器 LLaDA 在 MMAU 51.71 vs LLaMA3.1 28.40，MMSU 54.72 vs 38.40；LLaDA 双适配器比单适配器 +2.01（MMAU）、+3.16（MMSU）。

## 作者承认的局限

未单列 Limitations 章节。§5.1 指出音系与副语言任务明显偏弱，人类上限 89.72；§5.3 指出 IFEval 与头部模型差距大，说明小数据下音频条件指令对齐仍难；§6 说明实验仅用较小规模开源语料，计划再扩数据。

## 可支撑的论点

- 扩散语言模型可以当语音理解的冻结骨干，只训 36.7M 适配器就在 MMSU 超过 Qwen2-Audio-Instruct（56.04 vs 53.27），说明双向去噪不是文本专属（表 2）。
- 换骨干带来的收益大于换适配器：同数据同适配器下 LLaDA 比 LLaMA3.1 高 23.3 分（MMAU，表 5）。
- 本文认为“首个扩散音频语言模型”是作者的自述定位，2026 年已有其他团队进入该方向；表 4 的 VoiceBench 总分缺失，引用时不宜只挑 AdvBench 的 76.54。

## 可引用图

- 图 2（`images/c0d45c4eed3364d06c366e834bf6af2e01c8ab55d889a2006e345c721f87396c.jpg`）：两阶段训练流程，标清哪部分冻结、哪部分可训，适合讲参数高效迁移。
- 图 3（`images/060fc7870e330de260ef3bfc5717d0511f333031073cb6f747cc1cffce6c5dc4.jpg`）：推理时的块内并行与低置信重掩码，能说明 DLM 解码在语音任务上的具体形态。
- 图 1（`images/ec959f900b14a7ac9b41e6f04b4401153afd4dd642629be19beed511fb37f747.jpg`）：与 Qwen2-Audio-Instruct 的雷达对比，六项能力的强弱一目了然。

## 关联

应用。它是 LLaDA-V 之后把扩散语言模型推向新模态的一支，属于主线外延；其“冻结骨干 + 轻适配器”的做法可与其他 LLaDA 领域适配工作并列。
