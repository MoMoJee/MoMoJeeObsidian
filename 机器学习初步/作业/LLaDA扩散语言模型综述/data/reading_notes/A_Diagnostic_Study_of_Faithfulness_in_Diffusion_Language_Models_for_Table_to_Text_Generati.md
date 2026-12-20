# Merimi et al. 2026 — A Diagnostic Study of Faithfulness in Diffusion Language Models for Table-to-Text Generation

- 目录：`data/mineru/A_Diagnostic_Study_of_Faithfulness_in_Diffusion_Language_Models_for_Table_to_Text_Generati`
- 发表处：预印本（转换稿未标注会议或期刊；参考文献含 2026 年条目）
- 机构：CY Tech / CY Cergy Paris Université、MILA、Université Paris-Saclay & CentraleSupélec
- 类型：评测

## 问题

扩散语言模型用双向注意力迭代去噪，缺少严格从左到右的承诺；这种差异是否影响它对结构化输入的忠实度，此前没有在表格生成上单独检验。已有表格生成工作多用 BLEU 一类参考指标，未把“像参考”和“被源表支持”分开。

## 方法

在 ToTTo 上只保留高亮单元格，把表格序列化成文本；用 all-MiniLM-L6-v2 做稠密检索，构造 0/1/3/5/10-shot 的嵌套示例。比较 GPT-2、GPT-Neo、MDLM、LLaDA-8B 与 QLoRA 微调的 LLaDA；分别算 BLEU-4、ROUGE-L、BERTScore、Self-BLEU，以及以源表为前提、生成为假设的 NLI entailment。另做 30 例/模型的人工错误分类（k=3）。

## 数据与规模

ToTTo 5,000 条训练子集作检索库、500 条验证子集作评测；LLaDA 生成长度 64、扩散步 64、块长 32、温度 0、低置信重掩码；QLoRA 用 4-bit NF4、$r=16$、$\alpha=32$、1 epoch。单张 RTX 4050 Laptop，LLaDA 以 8-bit 加 CPU offload 运行。

## 主结果

- 最佳 BLEU：LLaDA+QLoRA 1-shot 24.15，LLaDA 5-shot 21.96，MDLM 7.93，GPT-Neo 5.74，GPT-2 4.64；对应 ROUGE-L 0.474/0.468，BERTScore 0.914/0.917。表 2。
- NLI：LLaDA 0-shot 0.781 为全表最高，1-shot 0.623，5-shot 0.516；QLoRA 最佳 BLEU 24.15 时 NLI 仅 0.355。表 2、表 3。
- LLaDA 从 0-shot 到 1-shot，BLEU 11.25→21.54，NLI 0.781→0.623；5-shot BLEU 21.96 而 NLI 0.516。表 3。
- QLoRA 相对预训练 LLaDA 的 BLEU/ROUGE/BERTScore 提升在 Holm 校正后不显著（$p_{\mathrm{Holm}}>0.05$）；1-shot 的 NLI 0.630 对 0.355（$p<10^{-5}$），矛盾率 0.013 对 0.068（$p<0.001$）。§2.3 给 0.630，表 3 同格为 0.623。
- 人工（k=3）：LLaDA Faithful 47%、Entity Substitution 23%、Topic Drift 10%；QLoRA 26.67%、40%、10%；GPT-2 0%、20%、40%。表 6。

## 作者承认的局限

只在 ToTTo 上做；只选了单卡可复现的小型开源模型，未含更大或指令微调系统，结论不能外推到整个范式；NLI 仍可能给实体替换打高分，忠实度评估本身未解决；人工只统计已写出的错误，未量化表格信息遗漏。

## 可支撑的论点

- 在 ToTTo 上，参考指标与源忠实度分离：LLaDA 5-shot BLEU 21.96 但 NLI 0.516，0-shot BLEU 11.25 而 NLI 0.781（表 2、表 3）。
- 本文认为这支持“表格生成不能只看 BLEU”的方法论判断，但验证集只有 500 条、人工只有 30 例/模型，具体数值不宜外推；QLoRA 把实体替换率从 23% 提到 40%，说明任务微调可能把错误从跑题改成换实体（表 6）。

## 可引用图

- 原文没有编号图，正文以表 1–8 呈现；`images/` 下 9 张裁切图未在 md 中引用，无法确认图号，故不列。

## 关联

批评。以 LLaDA 为对象检验表格生成忠实度，指出参考指标会掩盖实体替换，给 LLaDA 的应用边界提供一个负面证据。
