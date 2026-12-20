# Barbour & Zhan（年份未标注） — Inference-Time Feedback for Reasoning Controllability in Diffusion Language Models

- 目录：`data/mineru/Inference_Time_Feedback_for_Reasoning_Controllability_in_Diffusion_Language_Models`
- 发表处：预印本（文中未标注会议或期刊）
- 机构：New Mexico Institute of Mining and Technology
- 类型：评测

## 问题

科学 NLP 的下游解析器要求严格结构：固定标题、正确顺序、显式结束符、每节 bullet 数、不重复。自回归与扩散模型都可能违反，扩散的非顺序生成可能有利于全局结构，却更容易不终止或重复。已有的 grammar-constrained decoding 没有覆盖这些面向解析器的失败。

## 方法

固定 50 个科学任务 prompt，统一要求 Goal/Controls/Readout/Analysis/Pitfalls 五节、每节 2–4 个 bullet、250 token 以内，并以单独一行的 `<END>` 结束。五项二元约束用确定性字符串检查打分。比较自回归、MDLM、BD3LM、WeDLM 以及两种混合顺序（AR→diffusion、diffusion→AR），并加一个三调用的 draft–critique–revise 循环，不使用外部工具。全局分等于标题与顺序之和（0–2），局部分等于结束符、bullet 数、重复避免之和（0–3）。

## 数据与规模

50 个 prompt，覆盖 7 个科学领域。0.6B 规模用 Qwen3-0.6B、MDLM、BD3LM；8B 规模用 Qwen3-8B、WeDLM-8B。最大生成 256 个新 token。自回归用 $T=0.7$、top-$p=0.95$，扩散用 $T=0$。全部是推理评测，训练数据与算力未报告。

## 主结果

- WeDLM-8B：全局 1.320、局部 1.820；一轮修订后 $\Delta$ 全局 +0.200、$\Delta$ 局部 +0.740（表 2）。
- AR-8B：全局 1.120、局部 2.040；修订后 $\Delta$ 全局 -0.560、$\Delta$ 局部 +0.200（表 2）。
- 0.6B：AR 全局 0.640/局部 1.100（$\Delta$ +0.120/+0.920）；BD3LM 0.640/0.880（$\Delta$ -0.040/+0.960）；MDLM 0.640/0.860（$\Delta$ +0.240/+0.500）（表 2）。
- 扩散模型在标题存在与顺序上更稳，但结束符与 bullet 数更弱；修订主要提升结束符等局部约束，却可能破坏全局顺序（第 6.3–6.4 节、图 1）。
- 混合系统的结果不一致，取决于最后一段使用哪种解码（第 6.5 节）。

## 作者承认的局限

Limitations 明确写到：只测机器可检的结构，不测语义正确性或科学有用性；二元评分压缩了近失配情形；固定 schema 可能掩盖任务差异；只做一轮修订，未测多轮与早停；baseline 只覆盖解码架构差异与一个简单修复机制。

## 可支撑的论点

- 扩散 LM 的结构可控性不能用一个总分概括：全局结构（标题、顺序）与局部控制（终止、重复、bullet）表现相反（表 2）。
- 推理时 critique–revise 是无训练的通用修复手段，但对全局结构可能反噬，适合由快速检查器选择性触发（第 8.1 节）。
- 本文认为，50 个 prompt、单一固定 schema 的证据强度有限；它更适合作为“评测维度拆分”的方法论参考，而不是扩散优于自回归的普遍结论（表 2）。

## 可引用图

- 图 1（`images/c562edef61ff1e608b9de93af3d8de78c00d254dd4737b6d2ae3588c8fef51e4.jpg`）：各模型在五项约束上的 pass rate 热图，直接显示全局与局部的分离。

## 关联

同期（评测旁证）。它不扩展 LLaDA，而是用统一协议比较扩散与自回归的结构可控性，为“扩散 LM 的边界”提供外部评测视角。
