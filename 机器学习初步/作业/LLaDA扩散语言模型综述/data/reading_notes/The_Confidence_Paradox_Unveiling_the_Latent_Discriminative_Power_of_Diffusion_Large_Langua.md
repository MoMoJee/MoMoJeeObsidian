# Li et al. — The Confidence Paradox: Unveiling the Latent Discriminative Power of Diffusion Large Language Models in Mathematical Reasoning

- 目录：`data/mineru/The_Confidence_Paradox_Unveiling_the_Latent_Discriminative_Power_of_Diffusion_Large_Langua`
- 发表处：未报告
- 机构：上海交通大学计算机学院
- 类型：评测（不确定性分析）

## 问题

扩散语言模型能给出双向上下文下的 token 概率，但其作为置信度的含义缺少研究。已有工作只比生成质量，没分开校准（置信度是否等于正确率）与判别（能否把正确与错误答案排开）。作者用统一定义分别测量这两面。

## 方法

序列置信度取生成 token 的平均概率：AR 用 next-token 概率，LLaDA 在完全去噪后以 teacher forcing 做一次 $t=T$ 前向，不跨步平均。用 ECE（$B=15$）与 AUROC 评估，后处理比较全局温度缩放 TS 与按置信度分 $K=5$ 桶的 DATS。机理用算术结果与事实实体的最小替换探针各 500 对。

## 数据与规模

LLaDA-8B-Instruct 为主，另测 LLaDA2.0-mini、其 CAP 变体与 SFT 版；基线 Qwen2.5-7B、Llama-3.1-8B。数据集 GSM8K、SVAMP、MATH-500、GSM-Hard、TriviaQA、BBH 子集；数学任务生成长度上限 512（SVAMP 256），TriviaQA 64；LLaDA 用 $T=128$ 贪心解码；校准用 30/70 划分。

## 主结果

- 表 1、表 2：GSM8K 上 LLaDA 准确率 62.9、ECE 31.2%、AUROC 0.826；Qwen 为 79.8、11.7%、0.611。
- 表 1：MATH-500 上 LLaDA 准确率 15.6、ECE 73.5%、AUROC 0.836；Qwen 为 46.8、49.6%、0.549。
- 表 3：按运算步数分箱，ECE 从 21.8% 升到 41.7%，置信度–正确性相关从 +0.50 降到 +0.34，排序信息仍在。
- 表 5：GSM8K 30/70 划分下 TS 把 ECE 从 31.0% 降到 12.1%，DATS 降到 10.1%，AUROC 保持 0.826。
- 表 7、表 D.1：TriviaQA 上 AUROC 仅 0.533（Qwen 0.850）；算术替换使置信度掉 25.6 点，事实替换只掉 2.2 点。

## 作者承认的局限

以 LLaDA-8B 为主，结论可能依赖规模与训练质量；只研究结构化推理与单次置信度，不含代码与多跳问答；校准依赖小校准集，且随分布漂移；dLLM 覆盖有限。

## 可支撑的论点

- 反驳“扩散置信度严重失校准，所以没有实用信息”：同一分数在 GSM8K 上 AUROC 0.826，高于同规模 AR 的 0.611（表 2）。
- 反驳“扩散置信度就是正确概率”：它更像结构一致性的代理，难度越高越偏离概率尺度（表 3）。
- 这一优势有边界：开放域知识问答上 AUROC 接近随机，不能当作跨领域的正确性信号（表 7）。

## 可引用图

- 图 1（`images/40e742e3df478ce247f1007af69cd2b3f5176a13e1dd312d2daa46e39c73cf01.jpg` 等三张）：校准与重标定前后的对比。
- 图 2（`images/4752068c11c8728f96d5886f389bead9d4ebc319fd4509cc0ef34b4881a4394a.jpg`）：置信度提取与 DATS 分桶。
- 图 8（`images/46bd3ef8fef1d438cae1da87af64b87431e799f19e5dca0cdf545b79922a3083.jpg`）：算术与事实探针的置信度落差。

## 关联

批评。它既不接受“dLLM 概率不可信”，也不接受“可直接当概率用”，把 LLaDA 的边界从生成质量推进到不确定性语义。
