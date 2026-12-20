# Lee et al. 2026 — Unlocking the Potential of Diffusion Language Models through Template Infilling

- 目录：`data/mineru/Unlocking_the_Potential_of_Diffusion_Language_Models_through_Template_Infilling`
- 发表处：预印本（原文未标注会议；PDF 生成于 2026-06）
- 机构：首尔国立大学
- 类型：方法（训练无关）

## 问题

扩散语言模型的推理策略大多沿用自回归的前缀提示，条件只能放在回复之前。块式半自回归方法能稳定生成，却把双向生成限制在块内。作者认为，前缀提示没有利用 DLM 可在任意位置同时看上下文的特性，在需要全局规划的任务上会提前锁定错误结构。

## 方法

把回复写成固定锚点与待填段交替的模板 $S=[c,A_1,M_1,\dots,A_n,M_n]$，每个 $M_i$ 同时受前文与后续锚点约束，模型按 $p(M_i\mid c,A_1,\dots,A_n)$ 填段。提出 Dynamic Segment Allocation：每步检查段内最低 token 置信度，低于阈值 $\tau$ 就把该段扩 $\delta$ 个 mask，最多扩 10 次、每次最多 8 个 token。实验只改推理，不改权重，生成 128 token 全并行。

## 数据与规模

LLaDA-8B 与 Dream-7B，各取 base 与 instruct 版本；Dream 由 Qwen2.5-7B 微调而来。评测 GSM8K、MATH500、HumanEval、Trip Planning。未报告训练数据与算力；方法本身不训练。

## 主结果

- 四个模型版本（LLaDA/Dream 各取 base/instruct）相对 Vanilla 平均高 9.40 个百分点（表 1）。
- LLaDA-8B Instruct：GSM8K 49.58→71.49，MATH500 17.0→21.80，HumanEval 15.85→32.93；Trip Planning 12.13→12.06（表 1）。
- Dream-Base：GSM8K 8.87→44.58；HumanEval 18.29→29.88，Trip Planning 1.13→15.94（表 1）。
- 消融（Dream-Base，GSM8K）：Vanilla 8.87，仅锚点 24.94，加详细指令 36.00，再加 DSA 44.58（表 2）。
- 锚点位置扰动：默认 0.4458，提前 0.4033，推后 0.4359，压缩 0.4367（表 3）。
- 反例：LLaDA-8B Base 加前缀提示后 GSM8K 从 51.63 降到 22.74（表 1）。

## 作者承认的局限

当前 instruct 模型仍按传统 prompt 推理范式训练，不能充分利用 TI；实验以静态模板为主，作者把“按查询自动生成模板”列为未来工作。

## 可支撑的论点

- DLM 的高自由度可以被结构化锚点转成优势，不必靠块式约束压制（表 1、表 3）。
- 前缀提示并不天然适合 DLM；同一模型上，AR 式提示可能降低准确率（表 1，LLaDA-8B Base）。
- 本文认为，TI 的收益主要来自锚点提供的全局约束，而非模板里的自然语言指令；表 2 中“仅锚点”已比 Vanilla 高 16.07 个百分点。

## 可引用图

- 图 1（`images/914b2b216d1c42a4f920f721c80c4e5fa51fd5b93fe9f9c3f5e3a17dcb41f7f7.jpg`）：并行生成、AR 式提示与 TI 的轨迹对比。
- 图 2（`images/0be70c601fe2df853688285d6ca20c4a261c8fd87b4010e7cf384ffbde9a91db.jpg`）：TI 与 DSA 的整体流程。
- 图 4（`images/064ca10fd4c0b7ca6f8f5852d2fbeb32133e8829647377e5d2157fbdab9c9dc5.jpg`）：锚点先被填、空段随后并行补齐。

## 关联

扩展。它直接以 LLaDA-8B 和 Dream 为对象，属于 LLaDA 主线的推理侧结构化条件方法；与 Fast-dLLM 等加速工作互补，一个改条件结构，一个改解码调度。
