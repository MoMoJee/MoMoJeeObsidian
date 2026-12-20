# Khanna et al. 2025 — Mercury: Ultra-Fast Language Models Based on Diffusion

- 目录：`data/mineru/Mercury_Ultra_Fast_Language_Models_Based_on_Diffusion`
- 发表处：Inception Labs 技术报告（2025 年 2 月托管的 API 端点）
- 机构：Inception Labs
- 类型：系统（面向代码的商业扩散语言模型）

## 问题

扩散在图像、视频上已是主流，离散语言却长期停留在小规模实验。作者要回答：把扩散语言模型推到商业规模，并让并行生成真正变成端到端吞吐，是否可行。此前的比值估计扩散能减少前向步数，却没有改善墙钟时间。

## 方法

沿用离散扩散的前向-反向框架：前向马尔可夫链把 token 序列逐步加噪到先验，反向用 Transformer 参数化 $p_\theta(x\mid z_t)$，训练目标为噪声水平加权对数似然 $\mathbb{E}_t[\gamma(t)\mathbb{E}_{z_t}\log p_\theta(x\mid z_t)]$，$\gamma(t)$ 可自行设定；作者称这是对 Lou et al. 的扩展。生成从噪声出发，粗到细地并行改写多个位置。架构与扩散解耦，微调或 DPO 只需把自回归损失换成去噪损失。速度来自自研引擎：动态批采样、paging、并行推理定制 kernel，接口兼容 OpenAI。

## 数据与规模

参数量未报告；训练用“数万亿 token”，为网页抓取加筛选过的真实与合成专有数据；上下文 32768，可扩展到 128k；开发在 H100 集群，算力未报告。评测覆盖 HumanEval、MBPP、EvalPlus、MultiPL-E、LiveCodeBench、BigCodeBench、FIM；速度由 Artificial Analysis 用约 1000 输入、1000 输出的代码提示测得。

## 主结果

- 表 1：Mini 的 HumanEval 88.0、MBPP 77.1、EvalPlus 78.6、MultiPL-E 74.1、LCB 17.0、BCB 42.0，吞吐 1109 token/s；Small 为 90.0、76.6、80.4（原文截断）、737 token/s。Mini 的 HumanEval 与 Qwen2.5 Coder 7B、GPT-4o Mini 同为 88.0，二者吞吐为 195 与 59。
- 表 3：FIM 平均 Mini 82.2、Small 84.8，Codestral 2501 为 82.5。
- 表 4：Copilot Arena 延迟 0.25 s 排第 1，Elo 993 与 Codestral 并列第 2；GPT-4o 为 0.76 s、980。
- 摘要与 3.2.2 节：比速度优化的前沿模型平均快最多 10×；Small 在所有基准上优于 Mini。

## 作者承认的局限

未单列。可核实的缺口是：参数规模、token 精确值、算力与推理引擎均为专有；LCB 17.0 远低于同表多数基线，正文没有解释。

## 可支撑的论点

- 速度优势不是自动兑现：减少步数只是必要条件，还要动态批处理、paging 与定制 kernel（2.2 节、表 1）。
- 代码补全上并行去噪不必牺牲质量：FIM 平均 84.8 高于所有列出的自回归基线（表 3）。
- 本文认为，Mercury 与 LLaDA 同期但路线不同：它用比值估计扩散，没有 $1/t$ 掩码 ELBO，也没有同条件对照，数字不可直接比较。

## 可引用图

- 图 1（`images/1eeb56ee386931efc20ae6e4a3a1b110cc44b75ce6687b50778dfa5f031bfa94.jpg`）：Coding Index 与输出速度的散点，第三方评测，能说明质量-速度前沿被整体推移。

## 关联

同期。2025 年初的商业 dLLM，与 LLaDA 共享“并行生成可提速”的判断，但技术路线与证据形态（吞吐而非似然）不同，可作工业侧对照。
