# Du et al. 2026 — R²-dLLM: Accelerating Diffusion Large Language Models via Spatio-Temporal Redundancy Reduction

- 目录：`data/mineru/dLLM_Accelerating_Diffusion_Large_Language_Models_via_Spatio_Temporal_Redundancy_Reduction`
- 发表处：arXiv 预印本（未标注会议）
- 机构：佐治亚理工学院、NVIDIA
- 类型：方法（推理加速 + 轻量 SFT）

## 问题

dLLM 的并行解码没有变成实际延迟收益：相邻高置信 token 被逐个处理，同一 token 在相邻位置反复预测，已稳定的 token 又被反复重掩码。已有工作分别从阈值、缓存、注意力结构入手，没有把解码轨迹本身的空间与时间冗余作为统一对象。

## 方法

空间侧：对局部窗口算平均置信度，超过 τ_s 就整窗解码（式 2）；同一 token 在多个相邻位置出现时，取置信度最高处落子（式 3）。时间侧：某位置连续 m=3 步预测不变且末步置信度超过 τ_t，就直接定稿（式 4）。规则无需训练，同时用来给轨迹记冗余分 R_total=R_s+R_t。训练时同一 prompt 采四条候选，选答案正确且 R_total 最低者做 SFT；块大小 32，加互补掩码，LoRA rank 32，LLaDA 训 6 epoch、Dream 训 3 epoch。

## 数据与规模

基座 LLaDA-Instruct-8B、LLaDA-1.5、Dream-v0-Instruct-7B。训练 prompt 来自 GSM8K、PRM12K、Numina-Math、AceCode、Big-Math CN_K12；筛选后 LLaDA 约 52k、Dream 约 91k 样本。4 张 H200 训练，单张测延迟；生成长度 256，块长 32。

## 主结果

- LLaDA-Instruct-8B，GSM8K 5-shot（表 1）：Vanilla 13.1 s / NFE 256 / 77.03；R²(T) 1.7 s / 51.9 / 77.86，延迟 7.7×。
- 同表：MATH 4-shot 9.7→2.1 s，NFE 68.5，32.60；HumanEval 0-shot 5.8→1.7 s，NFE 64.3，36.59；MBPP 3-shot 7.7×，NFE 40.3，29.40→37.40。
- Dream-v0-7B：MATH 8.3→1.8 s（4.6×），NFE 66.1，36.88；HumanEval 4.7→0.9 s（5.2×），NFE 44.6，54.27。
- LLaDA-1.5 对 Fast-dLLM（表 2）：四个任务 NFE 降 21%–40%，准确率基本持平；三组件全开（表 3，GSM8K）NFE 86.4→63.1。

## 作者承认的局限

只在上述三个模型上验证，任务限于数学与代码，开放式任务和其他模型的冗余形态可能不同；无训练版本仍依赖阈值；冗余感知 SFT 需离线采数据与额外训练成本。

## 可支撑的论点

- dLLM 的延迟瓶颈有一部分不在算力，而在解码调度：提前定稿稳定 token、合并成簇 token，可在准确率不降时把 NFE 压到约四分之一（表 1、3）。
- 本文认为，R²(T) 在 MBPP 上把准确率从 29.40 提到 37.40，幅度明显大于其他任务，说明“低冗余轨迹”筛选可能同时筛掉了模板化推理；原文只用配对分析（表 10、11）间接支持，不能当作普遍结论。

## 可引用图

- 图 3（`images/0a4859fe21bf95898ad0e37b662104fea6a949f35792ed002fca4a36c7a13e9c.jpg`）：无训练冗余削减的整体流程，空间聚合与时间一致性如何嵌入每步解码。
- 图 4（`images/123f7f2b39cf3f8030486d80b37661cbade81203ba8d4ab2c636c9dc44927377.jpg`）：时间冗余示例，标出“与最终输出相同但未定稿”的步，适合解释 NFE 浪费。

## 关联

扩展。它把 LLaDA 的解码轨迹当作可优化对象，在 Fast-dLLM 的并行解码之上加空间聚合与时间定稿，属于 LLaDA 推理侧的直接延伸。
