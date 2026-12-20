# Shu et al. 2026 — Deferred Commitment Decoding for Diffusion Language Models

- 目录：`data/mineru/Shu_2026_Deferred_Commitment_Decoding_for_Diffusion_Language_Models`
- 发表处：arXiv 预印本（解析文本未标注会议）
- 机构：北京大学、华为
- 类型：方法（免训练解码）

## 问题

块式扩散为了兼容 KV cache，把序列切块后从左到右解码。块边界附近的 token 在还没看到右侧上下文时就被迫提交，作者称之为 Boundary-Induced Context Truncation（BICT），会带来低置信错误，数学与代码任务尤其明显。已有解码器仍在固定块或子块内挑 token，没有机制把高不确定 token 留到上下文更充分时再解。

## 方法

DCD 用置信度感知的滑动窗口替代固定块。窗口左端锚在最左的 mask，右端在“总长不超过 $s_{\max}$、窗口内 mask 数不超过 $s_{\mathrm{init}}$”的约束下尽量右扩（式 6–7）。每步只解码窗口内置信度不低于 $\min(\tau,\max_j \mathcal{C}(j))$ 的 token（式 8），高不确定 token 继续留 mask，等右侧上下文进入窗口。对半因果模型加 Dynamic Block Extension：当低置信 token 即将被迫提交、窗口又被大块右边界卡住时，临时把块右端扩 $e_{\mathrm{step}}$，上限为 block size 加 $e_{\max}$（式 9–10）。KV cache 用 prefix/dual，每解码 $B'$ 个 token 刷新一次（式 11）。全过程免训练。

## 数据与规模

全注意力模型：LLaDA-8B-Instruct、Dream-v0-Instruct-7B、Dream-v0-Base-7B；半因果模型：Fast-dLLM-v2-7B、NBDiff。评测 HumanEval、MBPP、MATH500、GSM8K、IFEval。默认 block 32、sub-block 8、batch 1、$\tau=0.9$、$s_{\mathrm{init}}=16$、$s_{\max}=128$。单张 A100 80G 或 A800。无训练。

## 主结果

- 全部设置平均提升 1.73%，解码时间平均减少 4.4%（同模型、同任务、同 cache 配置；表 1、6.2 节）。
- LLaDA-8B 平均 +1.16%，时间 0.0%；Dream-v0-Instruct-7B +2.63%，时间 −2.2%；NBDiff 平均 +5.22%，IFEval 单项 +16.5%（表 1）。
- LLaDA-8B 开 dual cache：MATH500 36.2→39.0，GSM8K 75.7→79.2，HumanEval 44.5→44.5（表 1）。
- Fast-dLLM-v2 只提升 0.62%，因其按固定 block 32 训练；加 DBE 反而 −1.30%（表 1、表 2）。
- DBE 对 NBDiff 平均 +1.14%、时间 +14.9%；对 Fast-dLLM-v2 为 −1.30%、时间 +6.3%（表 2）。

## 作者承认的局限

原文未单列 Limitations。6.2 节承认少数情况下 DCD 略低于块式或其他方法，归因于免训练解码的随机性，以及某些 token 即使扩大上下文仍然歧义；DBE 依赖模型对可变块大小的泛化。

## 可支撑的论点

- 块式 DLM 的瓶颈可以定位为块边界的上下文截断，而不只是模型容量；把高不确定 token 推迟提交，能在几乎不增时间的情况下平均提升 1.73%（表 1）。
- 本文认为，DCD 的收益随模型对变长、多块训练的适配度变化：NBDiff 最大、Fast-dLLM-v2 最小，解码策略不能脱离训练时的块分布单独谈。

## 可引用图

- 图 1（`images/7a82e2abefc1c8d0a11f74c40e6828d4c6c99574d9e4942c04a2bf4979ba79b8.jpg`）：DCD 的滑动窗口与延迟提交总览。
- 图 2（`images/9cc5a2ae969aa78eb349275990dd063cf4286cda1b70d3b3a9a896ac04e08ec8.jpg`）：块式解码与 DCD 在同一 MBPP 例子上的对比，直接展示 BICT 导致的错误。
- 图 3（`images/b542f55c326b3cac8caaa27591a37e0b8acb62a4b0154921150cd40e90209943.jpg` 等 3 张：`images/5e85eaaa369cc0133278db0e13d1c21c4bf93137f07aea371b1484db1ea9b9b7`、`images/d21b0361761c4c02c5082d461958695a8b182df8579b76d34f5d69067175f3d0`）：GSM8K 上各模型的置信度分布。

## 关联

扩展（推理侧）。它直接改 LLaDA、Dream 与 Fast-dLLM-v2 的解码过程，与 Fast-dLLM、dKV-Cache、AdaBlock 同线。
