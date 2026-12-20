# Zou et al. 2026 — Breaking Block Boundaries: Anchor-based History-stable Decoding for Diffusion Large Language Models

- 目录：`data/mineru/Breaking_Block_Boundaries_Anchor_based_History_stable_Decoding_for_Diffusion_Large_Languag`
- 发表处：未标注（预印本）
- 机构：中国科学技术大学、阿里巴巴高德（AMAP）
- 类型：方法（免训练解码）

## 问题

半自回归解码要求当前块全部解完才进入下一块。作者在 LLaDA-8B 上观察到，不少 token 在所属块开始解码前就已稳定，却要等到块边界才被提交，浪费步数；单步置信度或熵又会因局部波动误判。

## 方法

AHD 为未来块的每个位置维护长度 H 的历史分布缓冲，把当前步分布当 anchor，计算它与前 τ 步分布的 KL（式 4），再用指数衰减权重求和得 anchored consistency score（式 5–6）。分数低于阈值 ε 时，认为该位置已进入“绝对稳定趋势”，把它加入跨块解锁集合 $G_f$（式 7），与本块置信集合一起提交。方法只看已算出的 logits，不改模型、不训练。默认 ε=0.01、H=6。

## 数据与规模

语言域用 LLaDA-8B-Instruct 与 LLaDA-1.5，生成长度 256、块长 32；多模态用 MMaDA-8B-MixCoT，音频用 DIFFA。语言评测 7 个基准（HumanEval、MBPP、BBH、MMLU-Pro、TruthfulQA、Math、Asdiv），多模态 5 个，音频为 VoiceBench 的 5 个任务。另做长度 1024、块长 16/32/64/128、温度 0–1 的消融。算力未报告。

## 主结果

- LLaDA-8B：BBH 53.11→56.78（+3.67），步数 256→51.48（−80%）；HumanEval 40.85→43.29，步数 77.24（−70%）（表 1）。
- LLaDA-1.5：BBH 50.35→51.90，步数 −78%；HumanEval 42.68→43.90（表 2）。
- 多模态：MathVista 32.90→36.00，2.37×；GQA 50.52→50.58，16.40×（表 3）。
- 音频：OpenBookQA 36.50→38.50，步数 −78%；Wildvoice 2.80→2.76（表 4）。
- 长度 1024：BBH 53.28→59.82，步数 −94%；HumanEval 43.90→48.78（表 5）。
- 阈值 ε=0.02 与 H=6 为折中，H=2 明显退化（图 4b、4c）。

## 作者承认的局限

三条：参数随任务略有变化，增加新场景的适配成本；只在约 8B 模型上验证，未测 72B/256B；额外计算虽小，仍需向量化等工程优化。

## 可支撑的论点

- 块边界造成的延迟是可测的冗余，跨块提前解锁稳定 token 能同时减少步数并提高分数（表 1、图 1）。
- 本文认为，“提分”主要来自减少错误累积，作者用推理类基准的增幅支持这一点，但直接机制证据仍是稳定性轨迹与最终正确率的相关性（图 2），没有干预实验。

## 可引用图

- 图 1（`images/c1f564f2b9b01d34927662101871ab7cba88b43e0d30ade63397f84a8846b026.jpg`、`images/742c87d8b607e9e13c369a6e784f639109b0f41924c95935ea0d3910ca28ca19.jpg`、`images/d6a6cf18399f285365dad4b00d07977bab8fdcfaef1eaa6278133c4e9cdc4318.jpg`）：块边界延迟的热图、定性例子与首次稳定步分布。
- 图 2（`images/94c0eead947c04578d50166ccce1c3532686b976b655fdca28566c9c97c2b66a.jpg` 等）：置信度局部波动与稳定后的收敛趋势，是方法假设的依据。
- 图 3（`images/f1cd473eb3edfc890a2bc5ec026f39ddd567bdd080debe103fa0f63ab6c2250b.jpg`）：anchor 回溯与跨块解锁流程。

## 关联

扩展。与 Fast-dLLM、KLASS、Saber 同属 LLaDA 解码加速层，差异在于把“稳定”定义成历史趋势而不是单步阈值。
