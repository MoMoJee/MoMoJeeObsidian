# Song et al. 2025 — Seed Diffusion: A Large-Scale Diffusion Language Model with High-Speed Inference

- 目录：`data/mineru/Seed_Diffusion_A_Large_Scale_Diffusion_Language_Model_with_High_Speed_Inference`
- 发表处：arXiv 2508.02193（2025-08-05），原文未标会议
- 机构：字节跳动 Seed、清华大学 AIR、SIA-Lab
- 类型：系统（面向代码的大规模离散扩散模型）

## 问题

离散扩散做语言模型有两个瓶颈：纯随机顺序的去噪与语言的从左到右先验不匹配，学习效率低；迭代去噪又带来延迟，抵消并行优势。作者要在代码生成上同时解决质量与速度。

## 方法

模型是 dense Transformer，沿用 Seed-Coder 数据管线。前 80% 训练用 mask 吸收扩散（式 1–2）；后 20% 加入基于 Levenshtein 距离的编辑腐蚀（式 3–4），避免“未掩码 token 一定正确”的虚假相关，改善校准与自纠错。总损失由编辑去噪项与 mask 位置的 $1/t$ 重加权 ELBO 组成（式 6）。再用预训练模型采样轨迹、按 ELBO 选优做 constrained-order 微调（式 9）；再做 on-policy 学习，用 verifier 约束收敛并缩短轨迹（式 10–11）。推理用块级半自回归采样与 KV cache，块大小按前向延迟与吞吐权衡（图 2b）。

## 数据与规模

只用代码数据，沿用 Seed-Coder 管线；模型参数量未报告（表 1 的 Size 栏为“–”），训练 token 与算力未报告。速度在 H20 GPU 上测。评测含 HumanEval、MBPP、BigCodeBench、LiveCodeBench、MBXP、NaturalCodeBench、Aider、CanItEdit。

## 主结果

- H20 上 2,146 token/s（图 1），高于图中 1,489、1,109、737 等条目；作者图注说各家条件不同，速度不可直接比。
- CanItEdit pass@1 54.3，高于 Seed-Coder-8B 的 50.5 与 Qwen2.5-Coder-14B 的 52.9；Aider tries=2 仅 44.4，低于 Qwen2.5-Coder-14B 的 69.2（表 1）。
- LiveCodeBench v1–v6 为 33.7（图 1，1055 题；图中 30.8、25.0 等为对照）。

## 作者承认的局限

原文未单列 Limitations。Discussion 承认只做代码，首版不加 LongCoT 推理；图 1 注承认跨系统测速受硬件、数据与格式影响。

## 可支撑的论点

- 离散扩散可以在工业级代码模型上达到 2,146 token/s，同时保持与同量级自回归模型可比的 pass@1，说明并行解码不必然等于拿质量换速度（图 1、表 1）。
- 本文认为，Seed 的关键不在采样器，而在训练课程：编辑腐蚀、约束顺序与 on-policy 轨迹缩短共同把模型推向“少步也能对”的轨迹。

## 可引用图

- 图 1（`images/24ff628c4110ef1d434b3712f87708a72a265f91b37444ee06178c117b20eaca.jpg`）：八个代码基准的分数与 H20 测速并置，含各系统测速条件不同的说明。
- 图 2(a)（`images/0fd503e21f6a8acdfd61b3ddb72e39af671dc56e36ddb708a005a0441cf43c75.jpg`）：on-policy 训练中不同块大小的加速比变化。
- 图 2(b)（`images/7d9feb6c79c9e8f242e12c2be022f998941a5e07b1ea1761357aa87e301f2109.jpg`）：块大小与单次前向时间的权衡。

## 关联

同期。它与 Mercury、Gemini Diffusion 同属工业界大规模离散扩散路线，但专注代码；为 LLaDA 主线的速度边界提供外部对照。
