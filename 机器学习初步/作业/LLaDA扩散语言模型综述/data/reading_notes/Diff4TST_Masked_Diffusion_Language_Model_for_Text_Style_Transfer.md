# Ma et al. 2026 — Diff4TST: Masked Diffusion Language Model for Text Style Transfer

- 目录：`data/mineru/Diff4TST_Masked_Diffusion_Language_Model_for_Text_Style_Transfer`
- 发表处：未标注（引用含 2026 年工作）
- 机构：华东师范大学数据科学与工程学院、新加坡国立大学
- 类型：应用（基于 LLaDA 的可控文本改写）

## 问题

文本风格迁移主流用自回归 LLM，需要任务专用 SFT 或强化学习与奖励函数，训练成本高，且难以把“改风格”和“保内容”分开。掩码扩散的均匀噪声会鼓励整体重写，而不是只改少数风格词。

## 方法

以 LLaDA-8B-Instruct 为去噪器，序列为 PROMPT⊕X⊕[MASK]…⊕[EOS]，只对答案段加噪。用 Levenshtein 对齐源句与目标句，把目标 token 标为 [COPY] 或 [EDIT]；噪声调度改为 $\alpha_t(\mathrm{EDIT})=t$、$\alpha_t(\mathrm{COPY})=(1-r)(1-\cos \pi t)/2$，r 为该句编辑比例；损失权重对 [EDIT] 取 t、对 [COPY] 取 1−t，仍只算掩码位置。推理先按 LLaDA 的低置信度重掩码生成整句；再用 distilbert 风格分类器对 token 嵌入求梯度，取梯度范数最大的若干 token 重新掩码并再去噪，最多 5 轮。训练 10 epoch、学习率 $10^{-5}$、batch 16，采样 64 步。

## 数据与规模

GYAFC（Family & Relationships）、ParaDetox、CNN/DM（4 个可读性等级，每级 4000 训练对，测试 4000）、Yelp（5 个星级，每级 4000，测试 5000）。主干 8B；训练算力未报告。

## 主结果

- 表 1：GYAFC informal→formal 99.12，sNeuron-TST 80.80；formal→informal 84.56，sNeuron-TST 14.40；ParaDetox 两方向 98.36/96.34，sNeuron-TST 55.36/31.98。
- 表 1：内容保持 LaBSE 0.72/0.77，低于 sNeuron-TST 的 0.74/0.89；PPL 33.33/90.36，其中 formal→informal 高于 sNeuron-TST 的 81.46。
- 表 2：CNN/DM 平均 FRE 偏差 2.40，GPT-5 12.83、GPT-4o-mini 15.44、零样本 LLaDA 14.28、T5-large+PPO 5.55；Yelp 平均 STAR 偏差 0.084。
- 表 3：CNN/DM 达标率 93.77%，去掉风格感知噪声为 57.35%，去掉 refine 为 69.77%。

## 作者承认的局限

generate-then-refine 比单次自回归解码多若干迭代步，实时或低延迟场景的延迟会上升；实验只覆盖英文与句级改写，多语言、长文和篇章级风格迁移未验证。

## 可支撑的论点

- 在风格迁移上，掩码扩散可把“改哪些词”变成可监督信号，双向准确率从 80.8/14.4 提到 99.1/84.6（表 1）。
- 本文认为，表 1 的 LaBSE 与 PPL 并未全面超过基线，收益集中在风格强度控制，内容保持与流畅度仍有代价。

## 可引用图

- 图 1（`images/dbbde44e48de97d4dba7e094538098a4667458136ab4bad7f141525f38c0adb3.jpg`）：风格感知噪声调度与 generate-then-refine 的总览。
- 图 2（`images/9c100af2818e6789ccc0f91068d364aa0f1365f66a93f5fe985e2a1b099c26e1.jpg`）：一次改写中“重掩码—再生成”的 token 级示例。

## 关联

扩展。把 LLaDA 的通用生成能力迁到可控改写，属应用型扩展；按 token 类型改噪声的做法可直接接到 LLaDA 的 SFT 流程。
