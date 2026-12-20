# Sun et al. 2026 — PerceptionDLM: Parallel Region Perception with Multimodal Diffusion Language Models

- 目录：`data/mineru/Sun_2026_PerceptionDLM_Parallel_Region_Perception_with_Multimodal_Diffusion_Language_Model`
- 发表处：未报告（预印本，正文只写日期 2026-06-19）
- 机构：北京大学 MSALab、字节跳动，另有武大、中科院自动化所、新加坡国立
- 类型：应用（多模态扩散语言模型的区域感知）

## 问题

多模态模型做区域描述时，通常一次只处理一个 mask，逐区域、逐 token 自回归解码，区域数一多，延迟线性增长。已有的扩散视觉语言模型虽然能并行解码，但感知能力弱，也没人利用并行性同时描述多个区域。作者要一个既保持区域描述质量、又能把多区域合成一次去噪过程的模型。

## 方法

先建 PerceptionDLM-Base：SigLIP-2 视觉编码器 + 两层 MLP 连接器 + LLaDA-Instruct-8B 主干，只对回复 token 加掩码，损失是 LLaDA 的 $1/t$ 加权掩码交叉熵（式 2）。图像按 512×512 切块并做 pixel unshuffle 降 token 数。四阶段训练依次为连接器对齐、中期训练、指令微调、高质量 SFT。在此之上加三件东西：每个区域一个可学习提示向量，广播后与对应区域视觉 token 融合；从视觉编码器重放 RoI 对齐特征作为占位 token；结构化注意力，让区域 $R_i$ 的 token 只能看全局视觉 token、共享指令、自己的 RoI 特征和自己的描述片段，屏蔽其他区域的 RoI 与描述。于是多个区域的描述在一次去噪里生成，序列级与 token 级都并行。

## 数据与规模

基座 8B（LLaDA-Instruct-8B 初始化），四阶段样本量分别 1M、14M、22M、15M，32 张 H100 约三周。并行描述阶段用自建 ParaCaption-5.7M：COCONut 334k 图 / 3.4M mask，SA-1B 83k 图 / 2.3M mask，描述由 GAR-8B 生成再经 SAM3 与 Qwen3-8B 校验。评测 16 个多模态基准，加 ParaDLC-Bench（2345 条人工核验问题，GPT-5.2 作裁判）。推理 32 步，每 mask 生成长度 32。

## 主结果

- PerceptionDLM-Base 在 16 个基准中 15 个超过 LLaDA-V：MMStar 63.7 对 60.1，MMBench 85.0 对 82.9，ChartQA 91.6 对 78.3，MMVP 82.0 对 76.7，BLINK 60.3 对 50.9；MMMU 47.2 对 48.6 是少数落后项。表 1。
- ParaDLC-Bench 平均 62.4%（Pos 42.3 / Neg 82.4），LLaDA-V 35.2%、SDAR-VL 31.3%、Dream-VL 30.4%；AR 区域模型 GAR 69.5%、DAM 69.2%、PixelRefer 60.5%。表 2。
- 效率：TPF 2.9（其他扩散基线与 AR 均为 1），全基准推理 276 s；GAR 479 s、PixelRefer 718 s、LLaDA-V 3241 s。表 2。
- 恒定 4 mask/图时，完全并行使吞吐提升 3.44 倍，单图延迟从 10.04 s 降到 2.92 s。图 1(c)。
- 消融：去掉区域提示后平均仅 1.1%；改回全注意力降 6.2%（53.7→47.5）；去掉 RoI 特征重放为 51.3%。表 7。

## 作者承认的局限

推理速度仍受多步去噪限制，建议用步数蒸馏压缩；极密集或语义相近的区域仍会出现属性串扰；与先进自回归模型相比复杂推理有差距，作者把强化学习列为下一步。失败案例分析另列四类：跨区域属性纠缠、极小或被遮挡区域、编造该类物体常见但不存在的属性、细小文字 OCR 误读。

## 可支撑的论点

- 扩散模型的并行解码可以转化成真实吞吐收益：区域数增加时 AR 延迟线性上升，而该模型单图延迟基本稳定在约 2.9 s（图 1(b)(c)、表 2）。
- 并行生成多个目标时必须显式隔离注意力，否则跨区域串扰会吃掉大部分精度（表 7，全注意力降 6.2%）。
- 本文认为，表 2 里 DLC-Bench 一栏正文写 51.9%、表格写 53.1%，两处不一致，引用时以表格为准并注明；另外 ParaDLC-Bench 的分数由 GPT-5.2 打分，和 DAM/GAR 的人工基准不可直接横比。

## 可引用图

- 图 1（`images/ee79575c1341f0ea523f43e8ef8ceaa3a656189159bb7d9699363fdf6a57852a.jpg`、`images/c0391bb6e77ac02aed343645a6c281cf52445c2fd3fc8f577618a81feb059133.jpg`、`images/b8475837b849577514266a3d003abc181fff6d6fdbad19c3305fde987c45396d.jpg`）：并行区域描述示意、吞吐随区域数变化、固定负载下的并行加速。
- 图 2（`images/084e80ccdac3efe81df8b2aede754581fe824fd1609e23cc8f63bceb95567a80.jpg`）：区域提示、RoI 特征重放与结构化注意力的结构图。
- 图 7(a)（`images/3ed097dc55cf6cca8fbde059f59b683938a9006bf131a5851d89025a07fbf131.jpg`）：跨区域属性纠缠的失败例，可配合“并行需要隔离”的论点。

## 关联

扩展与应用。它把 LLaDA 的掩码扩散经 LLaDA-V 路线推进到区域级视觉感知，并把“并行解码”从速度指标变成可度量的吞吐优势；与主线的关系是验证扩散范式在多模态密集输出上的适用边界。
