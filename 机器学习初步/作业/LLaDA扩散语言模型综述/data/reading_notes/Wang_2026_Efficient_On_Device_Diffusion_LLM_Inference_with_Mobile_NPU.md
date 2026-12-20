# Wang et al. 2026 — Efficient On-Device Diffusion LLM Inference with Mobile NPU

- 目录：`data/mineru/Wang_2026_Efficient_On_Device_Diffusion_LLM_Inference_with_Mobile_NPU`
- 发表处：arXiv 2606.13740（预印本）
- 机构：清华大学、北京大学
- 类型：系统

## 问题

手机 NPU 擅长规则、稠密的矩阵运算，块式扩散语言模型的推理却是动态的：块内已提交 token 增多后，后期前向的有效工作量骤降；已提交 token 仍可能被改写，导致 KV 失效；模型权重、KV 与临时缓冲区超出 NPU 可见地址空间，触发频繁重映射与搬运。作者认为只把矩阵乘法卸给 NPU 不够。

## 方法

实现端到端框架 llada.cpp，含三项机制。Multi-Block Speculative Decoding 在当前块后期把未来块的 token 作为草稿一起前向，填满 NPU 的工作量，但不改变提交顺序。Dual-Path Progressive Revision 把仍不稳定的已提交 token 的 KV 刷新与 logits 计算放到 CPU 路径，NPU 继续做稠密去噪。Swap-Optimized Memory Runtime 用计算图与生命周期信息压缩 NPU 可见地址布局，并把数据暂存与 NPU 计算重叠。模型用 Q4_0 权重量化，块长 32。

## 数据与规模

主模型 LLaDA-8B-Instruct，对照 Llama-3-8B-Instruct，另测 Dream-7B。三台骁龙手机：OnePlus 12（SM8650，45 TOPS）、OnePlus Ace5 Pro（SM8750，65.25 TOPS）、OnePlus 15（SM8850，89.4 TOPS），均 16 GB。评测 GSM8K、BoolQ、ARC-C、HellaSwag 各 200 条，生成长度 32/64/128，温度 0。

## 主结果

- 相对“CPU + 前缀 KV 复用”基线，LLaDA-8B 端到端延迟降低 17–42 倍（摘要、5.2 节）。
- GSM8K、128 token 的分解：纯 CPU 2996.2 s；CPU+前缀 KV 607.0 s（4.94×）；NPU+前缀 KV 87.0 s（34.44×）；加 MBSD 59.8 s；加 STS 16.4 s（182.55×）；完整流水线 16.1 s（186.34×，表 6）。
- 单次去噪前向，32/64/128 个有效 token 上 NPU 比 CPU 快 8.87×/8.97×/9.64×（表 2）。
- 128 token 生成在 SM8750、SM8850 上快于同规模 Llama，最多 3.9×；SM8650 上仍慢于 Llama（摘要、5.2 节）。
- 质量：GSM8K 39.0→43.5，BoolQ 82.5→80.5，ARC-C 84.0→85.0，HellaSwag 51.0→49.5（表 5，200 条）。

## 作者承认的局限

原文未单列 Limitations。5.2 节明确写：SM8650 上 128 token 仍慢于 Llama；只卸 NPU 的基线在部分设置与 CPU 基线拉不开差距。5.7 节写：在自回归 Llama 上，NPU 反而使平均功耗高于 CPU，原因是小工作负载的调度开销无法摊销。

## 可支撑的论点

- 扩散 LLM 的并行解码与移动 NPU 的稠密矩阵吞吐相匹配，但持续供给 token 级并行工作是前提；单纯 offload 不足以加速（5.2 节、表 6）。
- 系统收益来自算法与内存层共同作用：STS 一步把 59.8 s 降到 16.4 s，单独 SOMR 只有 1.22×（表 6）。
- 本文认为，186.34× 的分母是纯 CPU，17–42× 的分母是“CPU+前缀 KV”，两个倍数不能混用；对外应写清基线。

## 可引用图

- 图 1（`images/0d21e65bcf510a69452ce94bb4e8eff6b09c5f458b0f8d8bb7af1ede07d2cf34.jpg`）：128 token 输出在 CPU、NPU 与 llada.cpp 上的端到端时间对比。
- 图 5（`images/67883f46e1262cd4b437f214867e505b417b55b3f540a36d230855d903f1b066.jpg`、`images/0578e9b007c35202fb2c74f9f87b3528bf1644a1ef7650441e23eddb3a9bb5f9.jpg`、`images/e3abbe3b0ae767e2db0ab20dbe548441752feb3efc1037a5f25c32e3712b73df.jpg`、`images/1a81fa461afc8d8915eeaedd99375bf53f8fb704984b31a8a24043c7cf2b899f.jpg`）：工作负载收缩、提交阈值、可跳过决策与 FFN 重映射尖峰，对应 token 提交、修订与内存访问三类问题。

## 关联

扩展。它把 LLaDA 推到手机端侧，属于主线中的系统与部署分支；其块式假设、KV 复用问题与 Fast-dLLM 同源，但优化对象换成了移动 NPU 与内存地址空间。
