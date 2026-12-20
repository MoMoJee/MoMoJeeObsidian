# Fan et al. 2025 — LLaDA-TTS: Unifying Speech Synthesis and Zero-Shot Editing via Masked Diffusion Modeling

- 目录：`data/mineru/LLaDA_TTS_Unifying_Speech_Synthesis_and_Zero_Shot_Editing_via_Masked_Diffusion_Modeling`
- 发表处：预印本（未标注会议或期刊）
- 机构：百融云创 BRVoice 团队
- 类型：方法 / 系统（语音合成与零样本编辑）

## 问题

LLM 式 TTS 用自回归解码，生成 N 个 token 要 N 次串行前向，10 秒语音约 250 次，延迟随句长增长。此前的 MaskGCT 用 MaskGIT 式解码，没有 LLaDA 的 $1/t$ 加权 ELBO，也没有利用自回归权重。

## 方法

只改两处：因果注意力换为全双向，下一 token 预测换为掩码扩散。序列沿用 [SOS, 指令, 文本, SEP, 音色 prompt, 目标语音, EOS]，只有目标语音参与加掩码。目标 token 以 $t\sim U(0,1)$ 独立加掩码，只在掩码位算 $1/t$ 加权交叉熵（式 1），文本与 prompt 恒可见。模型由 Qwen2-0.5B 自回归权重初始化，仅 `[MASK]` embedding 随机化，并用 Dream 的 label shift 搭桥。采样每步一次前向、并行预测全部掩码位，按 top-k margin 置信度线性解掩，共 T 步。编辑不训练：用 L16-H2 或 L11-H5 的注意力对齐文本与语音，受影响区间加 5 个（替换）或 3 个（增删）token 余量后重生成，两侧冻结。定理 1 在 ε-前向依赖下给出 AR 与双向最优预测器的 KL 上界 ε。

## 数据与规模

Qwen2-0.5B；6000 小时 Emilia（58% 中文、42% 英文，250 万句）；7×A100、学习率 $10^{-5}$、FP16；总 token 与 GPU 小时未报告。评测 Seed-TTS-Eval 的 test-zh、test-zh-hard、test-en，CER/WER 由 Paraformer 与 Whisper-large-v3 计算，SS 由 WavLM-large 计算。

## 主结果

- 表 1，64 步：test-zh CER 0.98%，CosyVoice 3-0.5B 1.21%，MaskGCT 2.27%；test-en WER 1.96% 对 2.24%，VoxCPM 1.85%；hard 7.04% 对 6.71%；SS 74.6 低于 78.0。
- 图 3：48 步 1.09%（约 2.6×），64 步 1.9×，96 步 0.74%。
- 表 2，匹配算力：从零 45.27%，AR 初始化加 label shift 0.98%；去 label shift 1.45%，hard 12.33%；只加载权重 99.97%。
- 4.5 节：注意力对齐 MAE 1.29 token（约 52 ms），比例对齐 2.99。
- 4.6 节只给编辑评测集与指标，抽取文本无结果表，编辑数值未报告。

## 作者承认的局限

需预先指定输出长度；当前实现非流式。

## 可支撑的论点

- 掩码扩散可迁移到离散语音 token，64 步达到同规模 AR 基线错误率，且无 KV cache（表 1、图 3）。
- AR 初始化有效源于声学 token 前向依赖弱，左上下文已接近双向后验（定理 1、表 2）。
- 本文认为，表 2 的从零训练只跑到匹配算力，说明的是收敛速度差异，不能据此断言掩码扩散在语音上必须依赖 AR 初始化。

## 可引用图

- 图 1（`images/7a1d0c6c7be614cb1e772e1cd2c9b6aaefcab1254d332cdf800155a5a5b515e0.jpg`）：双向 Transformer 逐步解掩，编码器与声码器不变。
- 图 2（`images/6957c43e95bc78a0e615df5844b6e038576c1557cecd0767271e334dcbc35b31.jpg`）：对齐、掩码、重生成三步编辑。
- 图 4（`images/690b97cc52c7b36309155594eefd335cdecf2298b2570e7ae32d6c7e86338200.jpg`）：64 步解掩顺序，左到右波前与置信度偏离并存。

## 关联

扩展。把 $1/t$ 掩码 ELBO 与 AR 初始化搬到语音，是目标函数跨模态迁移的证据，也继承“长度需预先给定”的约束。
