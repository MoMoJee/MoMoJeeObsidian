# Zhu et al. 2026 · LLaDA-MoE v2: Scaling Mixture-of-Experts Diffusion Language Models

- 目录：`data/mineru/Zhu_2026_LLaDA_MoE_v2_Scaling_Mixture_of_Experts_Diffusion_Language_Models`
- 发表处：未报告正式发表信息（正文无 arXiv 编号、会议或期刊；目录名标 2026）
- 机构：中国人民大学高瓴人工智能学院、蚂蚁集团
- 类型：方法（缩放律与大规模预训练）

## 问题

dLLM 的缩放研究此前集中在稠密架构，MoE dLLM 的设计基本照搬自回归经验。掩码去噪只监督被掩码位置，路由看到的也是带噪状态，这些差异是否改变最优 batch、学习率、算力分配和专家结构，此前没有系统答案。

## 方法

先做三组受控扫描。超参：158M、1B、3.6B 三个规模，$10^{18}$–$3\times10^{20}$ FLOPs，拟合 $B^*=0.374C^{0.3481}$、$\eta^*=64.8C^{-0.2447}$（式 2）。算力分配：$10^{17}$–$10^{20}$ FLOPs，按 $C=MD$ 做 IsoFLOP，拟合 $M^*=0.5152C^{0.475}$、$D^*=1.9411C^{0.525}$（式 3）。架构：在五个预算下分别扫激活率 $A$、专家粒度 $G$、共享专家比例 $S$。按结果训练 30B-A3B：128 个路由专家、top-8，另加 4 个专家宽度的共享专家，$A=9.09\%$、$G=8$、$S=33.3\%$，32 层、hidden 3072、GQA 32/4、词表 157,184。

相对 v1：总参数与激活从 7B/1.4B 提到 30.6B/3.4B；路由专家 64→128，新增共享专家；16→32 层，hidden 2048→3072；上下文 4k/8k→32k；训练 token 21T→23.5T；设计依据从经验配置改为上述缩放律。

## 数据与规模

30.6B 总参数、3.4B 激活（表 6，文中称 30B-A3B）。23.5T token，五段：10T+10T+2T+0.5T+1T，语料来自网页文本并做清洗、去重与有害内容过滤，上下文从 4K 扩到 32K，RoPE 从 10k 提到 500k；约 460k B200 GPU 小时。SFT 用 7M 指令对、3 epoch、8K packing，未加 RL。评测 15 项 base、8 项 SFT；半自回归块长 64，生成长度 1024，数学四项放宽到 4096；各基准 shot 数未报告，去噪步数等于生成长度。

## 主结论

- Base 平均 58.60，高于 SDAR Sci 的 54.82（+3.78）；HumanEval 50.00 对 33.54（+16.46），BigCodeBench 41.84 对 33.86（+7.98）。相对 Qwen3，MMLU 78.01 对 81.38、CEval 76.11 对 87.50、CMMLU 77.99 对 86.35，OlympiadBench 28.74 对 30.96、HumanEval 50.00 对 52.44（表 3）。23.5T 是 Qwen3 36T 的 65%。
- 对 v1：MMLU 78.01 对 64.59、GSM8K 83.93 对 66.41、MATH 54.72 对 36.10、HumanEval 50.00 对 45.73；图 5 显示在约 50% 训练 FLOPs 时已在 MMLU、GSM8K、KorBench 超过 v1，HellaSwag 不到 10%。
- SFT 后胜 SDAR Chat 七项：Math 80.02 对 77.80、Olympiad 46.44 对 34.93、AIME24 30.00 对 16.70、AIME25 20.00 对 10.80、MBPP 81.03 对 71.60、LCB 27.75 对 21.70、MultiPL-E 67.52 对 45.00；BigCode 35.53 对 39.39 落后。相对 Qwen3 no-think，Math 差 9.78、AIME24 差 2.80、MBPP 差 4.45，MultiPL-E 高 0.92（表 4）。
- 超参律在 $10^{20}$ FLOPs 给出 batch 3.43M、学习率 $8.27\times10^{-4}$；DeepSeek LLM 的 AR 律为 1.02M、$9.86\times10^{-4}$。分配上，数据侧指数 0.525 高于模型侧 0.475，稠密 dLLM SMDM 的模型侧/数据侧为 0.634/0.366（表 2、图 1、图 3）。
- 架构扫描中，$A$ 越小在大尺度越好（最小预算有例外），$G=8$–16 稳定，$S=33.3\%$ 跨尺度最优；DeepSeekMoE 取 25%，Qwen3 不设共享专家（图 4）。

## 作者承认的局限

未单列 Limitations。结论写明各缩放维度只单独变化，没有捕捉维度之间的交互；4.2 明确说明 SFT 后未加 RL。

## 可支撑的论点

- MoE dLLM 的 compute-optimal 分配比稠密 dLLM 更偏数据（D 指数 0.525 对 SMDM 0.366），照搬 0.5/0.5 的 Chinchilla 比例会低估 token 需求（表 2、图 3）。
- 30B-A3B 用 65% 的 Qwen3 token 在部分推理与代码项接近，但中文知识和 BigCode 仍落后（表 3、表 4）。本文认为“接近 Qwen3”只适用于作者列出的几项，不能外推到整体能力。
- $S=33.3\%$ 与 AR 的 25%/0% 不同，说明共享专家比例要按目标函数重新标定（图 4c）。

## 可引用图

- 图 1（`images/a01302ac01a0ff2d741f335141990bbfcbea861a7673d7032899123fd4575aab.jpg`、`images/ebfe6c881a1192f663df76e6c22b3cd38456713c61926051e5e00cfde8225212.jpg`）：batch 与学习率随算力的拟合曲线，并对照 DeepSeek LLM 的 AR 律，适合说明 dLLM 需要单独标定。
- 图 4c（`images/d85410ba696ea366d7c2e9f7f99bd95fa071b3d0bcdd2a6a1d32f75e5c727f36.jpg`）：共享专家比例的 U 形曲线，最低点在 33.3%，适合说明与 AR MoE 的结构差异。

## 关联

扩展。它把 LLaDA-MoE 的经验配置推进到缩放律驱动，是主线目前规模最大的一步；与 SDAR、Qwen3 同期对照，给综述提供“规模化后能力边界”的证据。
