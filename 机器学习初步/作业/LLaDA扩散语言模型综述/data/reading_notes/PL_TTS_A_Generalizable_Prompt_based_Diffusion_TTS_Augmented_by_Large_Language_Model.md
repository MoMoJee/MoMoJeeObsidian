# Li et al. 2024 — PL-TTS: A Generalizable Prompt-based Diffusion TTS Augmented by Large Language Model

- 目录：`data/mineru/PL_TTS_A_Generalizable_Prompt_based_Diffusion_TTS_Augmented_by_Large_Language_Model`
- 发表处：Interspeech 2024，pp. 4888–4892，doi:10.21437/Interspeech.2024-1429
- 机构：江苏大学计算机科学与通信工程学院、卡内基梅隆大学计算机学院
- 类型：应用（文本描述控制的语音合成）

## 问题

用自然语言描述控制 TTS 风格时，已有系统多把 BERT 当风格编码器，遇到训练集没出现的描述就明显退化；PromptTTS2 虽用 LLM 扩写 prompt，却仍用 BERT 做文本编码。另一问题是加入多种风格条件会让扩散声学模型更难训练，自然度下降。作者要同时处理“未见描述泛化”和“条件训练损伤自然度”。

## 方法

声学部分是 GradTTS 的连续扩散 TTS：content encoder 含 pre-net、6 层 Transformer 与时长预测器，denoiser 用 U-Net + linear attention，HifiGAN 做声码器。风格编码改用 Llama2-7b-chat，先用 LoRA 做 prompt tuning，在性别、音高、语速、音量四分类辅助任务上微调，再取最后一层最后一个 token 的隐状态，降到 64 维后与内容、说话人嵌入拼接。训练目标在 GradTTS 的 $L_{\text{dur}}$、$L_{\text{diff}}$、$L_{\text{prior}}$ 之外加入 $L_1$ 与 $L_{\text{SSIM}}$，五项等权；后两项在训练 25 epoch 后加入，以稳住收敛。

## 数据与规模

LibriTTS-R 版本的 PromptSpeech 数据：24,000 条以上、37 小时、1,191 位说话人（574 女、610 男），每条带性别、音调、语速、音量四种描述。batch 8、Adam、学习率 $10^{-4}$、60 epoch；Llama2 LoRA 的扩增因子为 16、学习率 $2\times10^{-4}$。主观测试 15 人，每人听 7 个系统 × 40 条语音。

## 主结果

- 表 1（LibriTTS-R 测试集，MOS 自然度）：PL-TTS 3.75±0.09，扩散版 PromptTTS 基线 3.52±0.11，GradTTS 3.67±0.09，真实语音 4.66±0.09。
- 表 1（风格一致率）：PL-TTS 性别 98.8%、语速 87.2%、音量 60.9%、音高 85.0%；基线分别为 91.8%、81.2%、60.8%、74.3%。
- 表 1（消融）：只用 Llama2、取平均 token 的 P2 自然度 3.43、音高 70.5%；取最后 token 的 P3 为 3.70、71.1%；再加 $L_1$ 与 SSIM 的 P4 为 3.75、85.0%，说明生成式损失主要补自然度与音高。
- 表 2（GPT-4 生成的未见描述）：PL-TTS 性别 99%、语速 79%、音量 60%、音高 79%；BERT 版 P1 为 97%、66%、53%、56%。

## 作者承认的局限

未单列 Limitations。讨论中承认：音量预测在所有系统中都低，作者归因于音量与其他因素强烈交互、人耳对小音量变化不敏感；加入 prompt 训练可能让 TTS 结果变差；主观评测只有 15 人，数据只来自 LibriTTS-R；未报告推理速度与参数量开销。

## 可支撑的论点

- 在未见风格描述上，LLM 风格嵌入比 BERT 更能保住语速与音高：语速 79% 对 66%，音高 79% 对 56%（表 2）。
- LLM 编码器单独用并不够：P2 的自然度 3.43 低于基线 3.52，配上 $L_1$/SSIM 后才到 3.75（表 1）。
- 本文认为，这篇与 LLaDA 无关：它的 “diffusion” 是连续声学扩散（GradTTS/SDE），LLM 只作文本编码器，既没有离散掩码，也没有并行 token 去噪；不能拿来支撑扩散语言模型，只能作为“LLM 辅助条件建模”的旁证。

## 可引用图

- 图 1（`images/d80a3a4745d896a2c97021ba197fecc6114abe28380f298e6497fb07f89c69fd.jpg`）：风格编码器、内容编码器与声谱去噪器的整体结构，虚线表示只在训练时使用的分支。
- 图 2（`images/5cb6cf9783f52d51b0fe0473536eb158bd86c905891cceefca6cdc351a456ac3.jpg`）：Llama2-7b-chat 的 LoRA prompt-tuning 流程。

## 关联

无关（同名“扩散”）。它属于语音生成中的连续扩散应用，与 LLaDA 的文本掩码扩散没有方法继承关系；若综述需要，只能放在“扩散术语的多义性”或“LLM 作为条件编码器”的旁注。
