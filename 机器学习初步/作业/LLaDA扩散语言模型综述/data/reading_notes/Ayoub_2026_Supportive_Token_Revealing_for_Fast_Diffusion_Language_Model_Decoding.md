# Ayoub et al. 2026 — Supportive Token Revealing for Fast Diffusion Language Model Decoding

- 目录：`data/mineru/Ayoub_2026_Supportive_Token_Revealing_for_Fast_Diffusion_Language_Model_Decoding`
- 发表处：未标注（预印本）
- 机构：海法大学、斯图加特大学、IMPRS-IS
- 类型：方法（免训练解码加速）

## 问题

dLLM 并行解码一次提交多个位置，提交太多会破坏相互依赖的 token，提交太少则步数下不来。现有置信度方法与依赖感知方法只回答“哪些 token 安全”，没有处理“剩余 token 缺少可见上下文而停滞”的瓶颈。

## 方法

AXON 作为插件叠在现有解码器上。先用两个亏空判据决定是否介入：步速亏空（式 3）与上下文亏空（式 5），合成 α 加权门（式 6），只在门开启时行动。介入时给候选 anchor 打分 $w_{ij}=A_{ij}(1-c_i)c_j$（式 1），即被不确定位置关注、自身又自信的掩码 token；再用 facility-location 覆盖目标（式 2）贪心选一组不冗余的 anchor，默认预算 $k=1$，另有按覆盖量自适应的 AXON_CVR。被选 anchor 提前揭示，作为下一步的上下文。整个过程不改权重。

## 数据与规模

3 个冻结 backbone：LLaDA-1.5、LLaDA-8B-Instruct、Dream-v0-Instruct-7B；4 个基准：GSM8K、Minerva-Math、HumanEval、MBPP；8×A100 80GB。无训练。默认 α=0.2（LLaDA）、0.9（Dream）。

## 主结果

- LLaDA-1.5+DAWN：GSM8K 80.82→81.20，NFE 54.2→49.5，TPS 30.55→33.02（表 1）。
- LLaDA-8B+LocalLeap：HumanEval 39.63→42.68（+3.05），TPS 71.20→76.66，NFE 61.4→63.1（表 1）。
- LLaDA-8B+DAWN：HumanEval 40.24→39.98，NFE 63.2→53.2；MBPP 30.80→32.40，NFE 50.0→44.4（表 1）。
- Dream+DAWN：GSM8K 73.16→74.83，NFE 52.08→51.3（表 1）。
- 覆盖目标消融：facility-location 平均 NFE 44.89，加性覆盖 45.95（表 2）。附录 C 记录单块内每步多解约 9%，28/32 对 26/32，整段约省 16 次前向。

## 作者承认的局限

三条：依赖冻结模型的 attention 与 confidence，二者只是影响力和不确定性的代理，校准差或注意力不反映依赖时收益有限；打分与选择有额外开销，长序列或大候选池需要更粗的近似；门、anchor 预算与基座配置仍构成质量-延迟权衡，最优配置随任务和预算变化，且只验证了纯文本推理与代码。

## 可支撑的论点

- 只保证“安全提交”不够，主动补上被关注的 anchor 能在多个 backbone 上同时降 NFE 并维持或提高准确率（表 1）。
- 本文认为，AXON 的收益集中在基座解码器已接近瓶颈的设置（如 DAWN 的 GSM8K、LocalLeap 的 HumanEval），表 1 中也有准确率略降的格子，不能概括为普遍提升。

## 可引用图

- 图 1（`images/5c059529df39a80a7573e897a474a1de231f8ead0473c95bc46e0ca8291e032b.jpg`）：基座提议、门控、anchor 选择与下一轮去噪的总览。
- 图 2（`images/e58b52add74e65a9f6e6456c66ea0e90c91a4885d2f82f1c3545825c6a0d409f.jpg`）：无 anchor 时的依赖核心与注入 anchor 后的分解，适合说明机制。

## 关联

扩展。针对 LLaDA-1.5、LLaDA-8B 的推理侧加速，与 DAWN、LocalLeap、Fast-dLLM 同属解码策略层。
