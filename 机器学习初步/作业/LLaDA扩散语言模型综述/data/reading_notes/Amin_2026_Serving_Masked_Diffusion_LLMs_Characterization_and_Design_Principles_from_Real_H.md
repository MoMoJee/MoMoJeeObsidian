# Amin et al. 2026 — Serving Masked Diffusion LLMs: Characterization and Design Principles from Real Hardware

- 目录：`data/mineru/Amin_2026_Serving_Masked_Diffusion_LLMs_Characterization_and_Design_Principles_from_Real_H`
- 发表处：预印本（原文未标注会议）
- 机构：弗吉尼亚理工大学
- 类型：系统 / 评测

## 问题

已有 dLLM 加速工作大多只测单请求延迟，缺少并发服务实测。自回归服务依赖每个请求每步只前进一个 token、请求互不影响的假设。掩码扩散每个请求需要不同数量的去噪步，作者要检查这些假设在真实硬件上是否成立。

## 方法

用 LLaDA-8B-Instruct 加 D2F LoRA，在单张 H200、bfloat16 上测量；D2F 把生成切成 32 token 的块，块完成与解掩码阈值取 0.5/0.9。延迟从 tokenization 计到 detokenization，并加同步。比较整批每步共享一次前向与每请求每步各跑一次，并用排队论推导超时规则 $T_{min}=S-1/\lambda$。

## 数据与规模

LLaDA-8B-Instruct，单张 H200，温度 0.2；GSM8K 100 条、HumanEval 64 条；生成长度 128/256/512/1024。调度模拟用 8 个实测 batch（$B=8$，$S=8.74$ 秒，CV 0.266）做 20,000 请求 Monte Carlo。无训练。

## 主结果

- 去噪步数只有 11 个离散档位：178、207、236，直到 468，每档间隔 29 步；图 2。步数几乎完全决定延迟，$r=0.9997$、$R^2=0.9994$、$p<10^{-99}$，图 3。
- 512 token 预算下 GSM8K 延迟 CV=0.272；基座模型同提示 CV=0.100，图 4。表 I 的 512 档为 CV=0.283、P50 6.46 秒、P90 9.72 秒、截断 3%、准确率 76.0%。
- 单请求耗时 10.28 秒，GPU kernel 仅 2.511 秒（24.4%），其余 75.6% 是 CPU 侧的块控制与调度开销；图 9。
- synchronized batching 在 batch 16 达到 1.939 请求/秒，相对单请求 0.121 请求/秒为 16.0×；图 7。四个早期信号的 $R^2$ 最高只有 0.150，低于作者设定的 0.5 门槛，图 5。

## 作者承认的局限

只测一种架构和一张 H200；任务与配置泛化分开做。调度只用 8 个实测 batch，32 batch 复测把容量估计改变了 24%，百分位应视为初步。未与 dInfer 比较。步数档位只对应一组阈值；batch 下质量未实测。

## 可支撑的论点

- dLLM 单请求服务的主要瓶颈在 CPU 调度而非 GPU 计算，共享每步前向可摊薄这部分固定开销（图 9、图 7）。
- 本文认为，16.0× 的比较对象是较弱的 per-request dispatch，作者也承认它不等于 vLLM 式连续批处理；引用时应写成“相对逐请求调度的上界”，不能当作生产服务的净收益。

## 可引用图

- 图 1（`images/b075f17bfd392c8871c4b9c823f3e31194c5a38e8d54575fd3d9ce3c1ba7fb0c.jpg`）：块阈值机制，说明离散步数档位的来源。
- 图 7（`images/734eab2c68c91a088f70370d9193d05ea605cabbc2a959fab8445aa48566f141.jpg`）：同步批处理随 batch size 的近线性吞吐，与逐请求调度的饱和对比。
- 图 9（`images/db13c7fd9e13ab8ed0ad2ab46e3ff5baddb394674e8a7996888a80f9d99052f3.jpg`）：单请求墙钟时间拆分，24% GPU kernel 对 76% CPU 调度。

## 关联

应用。它直接评测 LLaDA 系列模型的服务行为，属于主线在系统落地层面的扩展。
