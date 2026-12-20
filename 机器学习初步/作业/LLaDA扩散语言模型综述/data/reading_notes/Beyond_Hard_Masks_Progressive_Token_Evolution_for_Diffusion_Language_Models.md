# Zhong et al. 2026 — Beyond Hard Masks: Progressive Token Evolution for Diffusion Language Models

- 目录：`data/mineru/Beyond_Hard_Masks_Progressive_Token_Evolution_for_Diffusion_Language_Models`
- 发表处：未标注（预印本）
- 机构：浙江大学、新加坡国立大学、浙江工业大学
- 类型：方法

## 问题

掩码扩散把 token 压成二值状态：要么 [MASK]，要么已解码且不再修改。早期错误无法回退；每步为所有位置算了分布，却只提交少数位置，其余概率信息被丢掉。

## 方法

EvoToken-DLM 用概率分布诱导的软嵌入代替硬掩码，token 走四态：$[\mathrm{MASK}]\to \mathrm{Soft}([\mathrm{MASK}]\cup V)\to \mathrm{Soft}(V)\to[\mathrm{Decode}]$（式 1）。每步取 top-K 概率重新归一化，加权词嵌入得 $e^{dist}$，再按状态决定用纯掩码嵌入、掩码混合嵌入、纯分布嵌入还是最终词嵌入（式 2–3）。当前块内被选中的位置进入 Soft(V)，整块都到 Soft(V) 后统一解码（式 5）。训练用连续轨迹监督：从随机掩码状态展开 $\Delta\tau=4$ 步，每步都对 Ground Truth 算损失并反传（式 6–7），使训练与推理的迭代路径一致。方法不改架构，兼容 KV cache 与块扩散。

## 数据与规模

主模型 LLaDA-Instruct-8B；另测 LLaDA-1.5、Dream-Instruct-7B、D2F-LLaDA。用 S1K 微调 10k 步，学习率 1e-5，batch 8，训练块 512；单张 H200 约 10.7 小时、峰值 22.7G（表 S5）。评测 Countdown、GSM8K、MATH500、SVAMP，生成长度 128/256/512。

## 主结果

- NFE/生成长度=1：平均 Countdown 22.00→39.45（+17.45），GSM8K 77.66→80.74，MATH500 34.27→36.33，SVAMP 86.33→89.56（表 1）。
- 同一预算下并非每格都涨：NFE/长度=1/4 时 Countdown 512 从 16.41 降到 12.11（−4.30），SVAMP 128 从 81.00 降到 78.33（表 1）。
- 接 Fast-dLLM 的 KV cache 后，Countdown 128、NFE/长度=1 从 21.88 升到 36.33（表 2）。
- 用置信度阈值替代固定步数时，MATH500 上各阈值均高于二值掩码基线（图 7）。
- 换到 Dream-7B 与块扩散 D2F-LLaDA 仍提升（图 8、图 9）；推理延迟增加很小（图 10）。

## 作者承认的局限

一条：从自回归先验的模型初始化时，单向预训练与双向迭代精炼不匹配，训练更困难、收敛更慢；附录 D 给了对比。

## 可支撑的论点

- 保留并利用中间分布可以缓解硬掩码的不可逆性，在相同 NFE 下提高多数推理基准（表 1）。
- 本文认为，作者的平均值掩盖了低预算下的退化格，表 1 的 1/4 预算行说明该方法更适合每步提交较多的设置；引用时不宜写成全预算稳定占优。

## 可引用图

- 图 2（`images/efb6398d60155805780128462bc243e1264df7a79bad97d677bfa1d8958db27d.jpg`、`images/5140c18c4b80b18b2fab35d615e6852ca78cdcd19c92c1777af649daa46b6057.jpg`、`images/cdf711dde769960b2f42a14d6e429c2e31683d6ec43678a25fccf1b5ea592747.jpg`）：二值掩码与四态演化的对照及定量比较。
- 图 3（`images/9366e8ea765a3c4a3e23c5fa6e0865e37c426c04d3d357698ef9c96cc0203cac.jpg`）：块内逐 token 状态推进，适合说明推理流程。
- 图 4（`images/5ed950b3a821d47a126059116af2b93704ff3ac4e26c7e4c01f4bb425ffe7769.jpg`）：连续轨迹监督的展开与逐步反传。

## 关联

扩展。改的是掩码扩散的状态表示与训练目标，直接以 LLaDA-Instruct-8B 为基座，属于 LLaDA 主线的纵向扩展。
