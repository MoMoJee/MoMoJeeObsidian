# Feng et al. 2025 — Theoretical Benefit and Limitation of Diffusion Language Model

- 目录：`data/mineru/Feng_2025_Theoretical_Benefit_and_Limitation_of_Diffusion_Language_Model`
- 发表处：arXiv 2502.09622（预印本，原文未标注会议）
- 机构：北京大学、蚂蚁集团
- 类型：理论（掩码扩散的采样效率分析）

## 问题

掩码扩散每步并行出多个 token，看似比自回归省。但作者在 GSM8K、MBPP 实测 Dream-v0-Base-7B 与 LLaDA-8B-Base，在 64–512 步内相对 Qwen2.5-7B 的准确率与效率都落在第三象限；即使改成从左到右每步出一个 token，也无配置进入第一象限。

## 方法

在 HMM 框架下分析 MDM 的逆向采样，用两个指标：TER 按困惑度定义（式 4），SER 为一减去模型落在目标语言支撑集内的概率（式 5）。核心条件是小学习误差（Assumption 4.1）：逆向模型与真实逆向分布的 KL 处处小于 $\epsilon_{\text{learning}}$。定理 4.2：当 $L>O((n-1)/\epsilon^{n+0.5})$ 时，对任意 n-gram 存在掩码调度，使 $N=O((n-1)/\epsilon^n)$ 步后 $\log\text{TER}$ 只比最优高 $\epsilon_{\text{learning}}+4\epsilon\log|V|$，步数与 $L$ 无关。定理 4.4：存在词表大小 16 的 HMM，当 $\epsilon_{\text{learning}}\le1/128$、$N=CL$ 时仍有 $\text{SER}>1/2$。

## 数据与规模

合成 2/3/4-gram 与 HMM，各 100 万条样本，序列长 512/1024/2048，各取 2000 条评测；Transformer 骨干训练 20 epoch。真实模型只用于动机实验，未训练；参数量未报告。

## 主结果

- 图 1（GSM8K，8-shot）：Dream 用熵采样、LLaDA 用低置信采样，在 64/128/256 步下相对 Qwen2.5-7B 都是更慢更差，对从左到右的 MDM 基线亦然。
- TER（表 1）：约 512 步即与 AR 持平，且 $L$ 从 512 到 2048 基本不变；2-gram、$L=2048$ 时 3.67 对 3.66。
- SER（表 1）：2-gram、$L=2048$ 用 2048 步准确率只有 73.1%，AR 为 99.7%；4-gram、$L=512$ 为 74.3%，AR 为 99.5%。
- 推理时间（表 2，512 步）：MDM 为 3.1/4.2/4.7 秒，AR 为 1.7/3.3/7.0 秒；低 TER 目标下 MDM 在长序列上更快。

## 作者承认的局限

只分析形式语言（HMM 与 n-gram），与真实语言模型仍有距离；只覆盖掩码扩散，SEDD-uniform 等未涉及；定理 4.2 需存在合适掩码调度，定理 4.4 是最坏情况构造，都不是对任意训练好模型的经验保证。

## 可支撑的论点

- “扩散比自回归快”不是范式的固有属性，而是指标的函数：追求困惑度可用常数步，追求整句正确则步数至少随长度线性增长（定理 4.2、4.4）。
- 推理链这类要求整句正确的任务上，MDM 每步计算又是 $O(L^2)$，相对带 KV cache 的自回归没有效率优势（4.3 节、图 1）。
- 本文认为，这给 LLaDA 类模型划了边界；重掩码（附录 E.3）与 ddpm_cache（附录 B.3）都不能绕开该下界。

## 可引用图

- 图 1 左（`images/fc2a2bc9743ac255a670fd92284b396dabf4058fc508b4d22c57b96b566bcf4a.jpg`）：GSM8K 上相对 Qwen2.5-7B 的准确率-效率象限图，MDM 全在第三象限。
- 图 1 右（`images/e42c1e2fefd7629b02b1f26e1f3e38f35fd24ce4f2f716ae9fc4345650e38e2b.jpg`）：改用从左到右 MDM 基线后的同一张图，排除数据与训练差异。

## 关联

批评。它为 LLaDA 主线提供“何时不该用扩散”的判据，与 FastDiSS、Focus-dLLM 等加速工作对照：后者优化常数因子，前者指出 SER 目标下步数下界无法用工程手段消除。
