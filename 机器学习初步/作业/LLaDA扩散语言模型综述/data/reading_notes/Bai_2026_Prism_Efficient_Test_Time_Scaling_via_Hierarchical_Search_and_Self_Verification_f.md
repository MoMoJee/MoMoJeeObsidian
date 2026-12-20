# Bai et al. 2026 — PRISM: Efficient Test-Time Scaling via Hierarchical Search and Self-Verification for Discrete Diffusion Language Models

- 目录：`data/mineru/Bai_2026_Prism_Efficient_Test_Time_Scaling_via_Hierarchical_Search_and_Self_Verification_f`
- 发表处：未标注（预印本）
- 机构：多单位合作（正文只给上标编号，未列单位名）
- 类型：方法（推理时扩展）

## 问题

现有 test-time scaling 多围绕自回归树搜索设计；dLLM 并行去噪不支持前缀式扩展，best-of-N 需要 $O(NT)$ 次前向，外部验证器又增加显存和部署复杂度。

## 方法

PRISM 把宽度扩展改成三段式分层轨迹搜索（HTS）：高噪声段保留 N 条轨迹做探索；中段按几何衰减 $W_t=\max(\lfloor Nd^{-(T_p-t)}\rfloor,K)$ 逐步剪枝；最后只精炼 K 条。剪枝信号不用外部模型，而是把同一 dLLM 当二分类验证器，用 Yes/No 专用提示读两个 token 的 logit，取 softmax 得 SVF 分数（式 3）。每次剪枝保留 top-S 种子，用局部重掩码生成子代：保留高置信“逻辑骨架”，只把低置信位置重新加掩，避免从头再来。总去噪成本约 $O(N+KT)$。

## 数据与规模

LLaDA-8B-Instruct、Dream-7B-Instruct、LLaDA-2.0-mini；GSM8K、MATH-500、HumanEval、MBPP，全部零样本。默认 N=16、K∈{2,4,8}、S=K/2；数学生成长度 256，代码 512；无训练，训练算力未报告。计时在单张 H100 上完成。

## 主结果

- LLaDA-8B，K=8：GSM8K 67.58→85.30，用 1048 NFE 加 33 次 SVF；best-of-16 为 87.50，用 4096 NFE（表 1）。
- 同设置：MATH500 26.40→42.80，HumanEval 54.88→79.27，MBPP 21.80→38.20（表 1）。
- Dream-7B，K=8：GSM8K 39.09→53.94；LLaDA-2.0-mini 52.35→75.91（表 1）。
- 消融：去掉 SVF 改为随机剪枝，K=2/4/8 分别降 3.56/4.32/3.71 点；去掉局部重掩码降 1.13–1.89 点（表 4）。
- SVF 对中间解的 F1 为 0.63–0.73，ECE 随去噪推进下降（表 5）。TruthfulQA 的 ROUGE-1 为 31.8，LLaDA 为 27.1，耗时 1048s 对 941.5s（表 2）。

## 作者承认的局限

未单列 Limitations。Impact Statement 写明自验证在分布外输入上可能不准或过度自信，方法继承基座模型的偏见，并可能被用于生成有害内容。

## 可支撑的论点

- dLLM 的宽度扩展不必让所有轨迹跑完，在早中期用自验证剪枝可把 NFE 降到 best-of-16 的四分之一左右而保持接近的准确率（表 1、图 1）。
- 本文认为，SVF 只是启发式排序信号，不是概率权重，因此 PRISM 与 SMC/PG-DLM 的收敛保证不属同一类（§2）；表 5 的 ECE 也说明它在中段仍偏保守。

## 可引用图

- 图 1（`images/dca516911f74ce8cf366bfdbf7dda1a4bdb1ba6c15505bb8ad2b179adc2d76e9.jpg`）：best-of-N 与 PRISM 的准确率-NFE 曲线，直接支撑效率主张。
- 图 2（`images/a5dec771afc130182c103dbedd59a47db8c5abed75027deee25b211db293bd18.jpg`）：探索、剪枝、精炼三段与局部重掩码的总览。

## 关联

扩展。属于 LLaDA/Dream 推理侧的 test-time scaling，与同期的宽度扩展和验证器工作对照。
