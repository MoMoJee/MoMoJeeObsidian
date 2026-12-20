# Kumar 2026 — Discrete Diffusion Language Models Are Training-Free Multi-Label Classifiers

- 目录：`data/mineru/Kumar_2026_Discrete_Diffusion_Language_Models_Are_Training_Free_Multi_Label_Classifiers`
- 发表处：原文未标注（预印本格式）
- 机构：海得拉巴国际信息技术学院
- 类型：应用（training-free 多标签文本分类）

## 问题

已有的“扩散模型当分类器”工作只做单标签图像：比较各类条件下的重建损失。多标签文本不一样：$m$ 个标签有 $2^m$ 种组合，标签之间还有依赖，把整串答案塞进一个提示会引入训练时没见过的长全掩码后缀。作者发现这种拼法有个具体故障：第一个答案槽会塌缩成几乎恒为正，GoEmotions 上 99.4%、Reuters 上 100% 判为 yes，macro-F1 被拖到接近 0，而 micro-F1 又被“earn”这类高频标签的基数撑住。

## 方法

不用任务微调，也不用 NLI 数据训练；只用 200 条带标签的验证样本选阈值、温度与提示模板。推荐做法是逐标签蕴含打分：每个标签单独构一个短提示“Document: … Question: Does this document express {label}? Answer: [MASK]”，读唯一掩码位置上 yes 与 no 的 log-odds $u_i$，再按 $\sigma(u_i/T)\ge\tau_i$ 判正。因为每个标签都落在同一个句法位置，分数对标签顺序置换不变，也就不再受“第一个槽”影响。理论部分给出置换不变性、阈值匹配加权 Hamming 下的 Bayes 最优与超额风险界，以及短名单对 recall／F1 的上界。另试了局部迭代的 Joint Set Refinement，结果在所有配置下都变差，作为负结果保留。EURLEX 标签太多，用 SBERT 取 $k=32$ 的文档相关短名单。

## 数据与规模

两组骨干：LLaDA-8B（Base／Instruct）与 Dream-7B（Base／Instruct），后者由 Qwen2.5-7B 初始化、分词器不同。六个数据集：GoEmotions（28 标签）、Reuters-21578（20）、EURLEX57K（100，短名单 32）、ECtHR Task A（10）、Jigsaw Toxic（6）、AAPD（54，全标签）。测试集 800–1500 条，单张 RTX 5090 32GB，bf16 推理。对照包括 BART-MNLI、DeBERTa-NLI、Qwen2.5-7B-Instruct、SetFit 以及监督 BERT／RoBERTa／T5。

## 主结果

- 表 3（LLaDA-Instruct 逐标签，micro/macro）：Reuters 60.6/67.2、ECtHR 48.8/43.3、Jigsaw 37.9/20.5、GoEmotions 26.6/22.4、EURLEX 11.9/9.2、AAPD 8.5/8.4。同表 Qwen2.5-7B 在 GoEmotions 为 27.3/25.6，在 ECtHR 只有 40.3/38.3。
- 表 6（Reuters 逐项消融）：全掩码单槽 41.6/10.9 → 逐标签 40.6/38.2（macro +27，micro 基本不变）→ 换 Instruct 60.6/67.2 → 调模板 78.1±2.7/66.0±2.9 → 混合 ensemble 82.4/79.3（含 SetFit，已不属 training-free）。
- 图 2：GoEmotions 首槽平均 log-odds +1.13、正例率 99.4%；Reuters 首槽 +1.23、正例率 100%；换标签顺序后塌缩跟着移到新的首槽，说明是位置效应。
- 表 5（模板敏感）：Reuters 用“main topic {label}?”到 80.5/68.8，Jigsaw 用“contains {label}?”到 45.1/28.5；EURLEX 所有模板都没改善，作者归因于检索瓶颈。
- 表 4：Instruct 相对 Base 在 9/10 个（数据集，家族）格上 macro 更好、8/10 格 micro 更好。

## 作者承认的局限

理论针对加权 Hamming，不直接覆盖 micro／macro-F1；结论依赖 200 条验证集（原文标出 Reuters 模板调优时的 τ≈2.7），对切片敏感；提示模板选择会实质改变结果；局部 JSR 是负结果；EURLEX 这类大标签空间受检索召回上限约束（$k=32$ 只召回 31.2% 的 gold 标签，micro-F1 被压到约 47 以下）。

## 可支撑的论点

- 多槽全掩码打分会把“答案在序列中的位置”变成混杂变量，macro-F1 可被单一槽的塌缩压到近零；把每个标签放到同一句法位置即可消除这一伪影（表 6、图 2）。
- training-free 的扩散分类器在若干数据集上接近甚至超过 NLI 与同规模 AR 基线，但在大标签空间里上限由检索决定，而不是由扩散打分决定（表 3、表 17 的召回）。
- 本文认为，表 6 最后的 82.4/79.3 含 SetFit 成分，不能算作“扩散模型 training-free 达到”的结果，作者自己在表注里也做了区分。

## 可引用图

- 图 1（`images/c038ec27109e9c3764c27a9762c19af99caf7d147b18b4565bd0ca2e7cc7700c.jpg`）：两种打分模式的对照，左侧是全掩码多槽，右侧是逐标签单槽。
- 图 2（`images/c3b690ebe916bbe2195ec8577acc019b0c5c0b26d5d9e0e181dcae7b270c350c.jpg`、`images/ccab1a722e875659d3d92f5dc775f781824e653ffd5cf637b2a8ffbffec757ab.jpg`）：GoEmotions 的逐槽 log-odds 与正例率，首槽塌缩一眼可见。

## 关联

应用。它把 LLaDA／Dream 当作现成的掩码去噪器来做判别任务，暴露的是“全掩码后缀”这一训练—推理分布差，属于主线模型在非生成场景的边界测试。
