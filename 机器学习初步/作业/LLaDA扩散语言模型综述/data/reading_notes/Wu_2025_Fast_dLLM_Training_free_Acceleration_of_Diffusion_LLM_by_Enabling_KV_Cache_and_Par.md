# Wu et al. 2025 — Fast-dLLM: Training-free Acceleration of Diffusion LLM by Enabling KV Cache and Parallel Decoding

- 目录：`data/mineru/Wu_2025_Fast_dLLM_Training_free_Acceleration_of_Diffusion_LLM_by_Enabling_KV_Cache_and_Par`
- 发表处：arXiv 2505.22618（预印本）
- 机构：香港大学、NVIDIA、MIT
- 类型：系统（训练无关的推理加速）

## 问题

开源扩散语言模型的实际吞吐常低于自回归模型，原因有两个。双向注意力使标准 KV cache 不能直接套用，每一步都要重算整段前缀；并行解码一次提交多个 token 时，条件独立假设破坏 token 间依赖，质量随并行度下降。作者要同时处理这两个瓶颈，且不重新训练模型。

## 方法

采用块式解码：块间复用已生成部分的前缀 KV，块内多个去噪步复用同一份缓存，块结束再统一重算；DualCache 进一步缓存由 mask 组成的后缀。并行解码改为置信度阈值：只提交置信度超过 $\tau$ 的 token，若没有 token 过阈值就至少提交最高置信的一个。另有 factor 策略，按 $(n+1)(1-c^{(n)})<f$ 选每步提交数。定理 1 给出条件：若每个待提交 token 的边际置信度都大于 $1-\epsilon$ 且 $(n+1)\epsilon\le1$，并行贪心与顺序贪心同解；这为“高置信才并行”提供依据。

## 数据与规模

LLaDA、LLaDA-1.5、Dream、LLaDA-V。GSM8K、MATH、HumanEval、MBPP，生成长度 256/512/1024，5-shot 与 8-shot。单张 A100 80GB，未用其他推理加速框架；缓存块大小默认 32，置信度阈值默认 0.9。

## 主结果

- LLaDA、GSM8K 256：6.7→54.4 token/s（8.1×），准确率 79.3→78.5；GSM8K 512：3.2→35.3（11.0×），77.5→77.2（表 1）。
- HumanEval 256：30.5→114.1（3.7×），41.5→43.3；MBPP 512：4.3→39.5（9.2×），14.8→13.8（表 1）。
- 单独缓存为主表带来 1.3–3.3×；单独并行在主表为 2.5–5.8×，8-shot/1024 的 No Cache 行为 13.3×（表 1、表 4）。
- 8-shot、1024 token、DualCache 加并行：0.7→19.3 token/s，27.6×，准确率 77.3→76.0；同设置 PrefixCache 为 18.6×（表 4、表 5）。
- Dream、MBPP 512：9.4→73.6（7.8×），55.6→55.2（表 2）。
- LLaDA-V：MathVista 2.84→28.2（9.9×），59.2→56.6；MathVerse 2.75→23.3（8.5×），28.5→28.6（表 3）。

## 作者承认的局限

原文未单列 Limitations，4.3 节“Decoding Efficiency Analysis and Limitations”写：小 batch 下缓存后吞吐可持平或超过 LLaMA，batch 增大后 LLaDA 吞吐在 batch 8 后进入平台，仍难敌自回归的批处理扩展；全注意力使扩散模型解码的计算开销偏高。缓存本身是近似，块越大精度越容易受上下文错配影响。

## 可支撑的论点

- 27.6× 是“DualCache（前缀与后缀 KV 复用）+ 置信度并行解码”在 8-shot 长 prefill、1024 token 生成下相对原版 LLaDA 的端到端吞吐倍数，分母是 vanilla LLaDA；同一表里只开并行为 13.3×，只开缓存在主表最多 3.3×，不能把 27.6× 归给其中一项（表 1、表 4、表 5）。
- 两个机制互补：缓存压低每步前向成本，并行减少步数；倍数随 prefill 与生成长度增加而变大，短序列上收益有限（表 4、表 5）。
- 本文认为，27.6× 是特定配置的上限值，不能当作所有部署场景的通用加速比；引用时应同时给出 shot、长度、缓存类型与阈值。

## 可引用图

- 图 1（`images/ae8475f818475daaa5c25516f02b4a731b9f7f2b41b9c1cbf714e4597567eda9.jpg`、`images/da8a03fd79a9c53552b898b9dcdd4044d070e6770fb2f0c8a3f68923a9aa221d.jpg`、`images/fde99d663b8661c0136a3d50c6f543cf190c4fc3a20abea4b56a5bd3d39392b5.jpg`）：吞吐—准确率、每步 token 数分解与端到端加速，能直接说明 27.6× 的构成。
- 图 2（`images/32d4015e3efc8ba4a453d90a143ae054d876c17dd4e32b8ad08f1d46eb1d7897.jpg`、`images/9ebc6018226f3b8d3c57cf016472b505ef76bc1cdc35056b5f6c15fae5c6e823.jpg`）：前缀缓存与 DualCache 的块式示意。
- 图 3（`images/e664ccec44b306423408e85b05c27a5c22de3ef6c87837ffc14b4c296c063458.jpg`、`images/304231fabaa45ee58e24899d965a967f5595886ef9f392458aa720965452a484.jpg`）：相邻步 KV 余弦相似度，支撑“近似缓存可行”。

## 关联

扩展。它直接以 LLaDA 与 Dream 为对象，是 LLaDA 主线上较早的训练无关加速工作；后续 dLLM-Cache、Sparse-dLLM、Dynamic-dLLM、llada.cpp 都在“缓存复用 + 并行解码”这条线上继续做细粒度调度。
