# Ye et al. 2025 — Dream 7B: Diffusion Large Language Models

- 目录：`data/mineru/Dream_7B_Diffusion_Large_Language_Models`
- 发表处：arXiv 2508.15487（2025）
- 机构：香港大学、华为诺亚方舟实验室
- 类型：方法（从 AR 权重初始化的 7B 掩码扩散模型）

## 问题

离散扩散语言模型在 7B 级仍落后同量级自回归模型，从零预训练成本又高。作者验证两条路线：用预训练 AR 权重初始化扩散模型，以及用 token 级噪声重排程弥补整句统一噪声的粗粒度。

## 方法

沿用掩码扩散的加权交叉熵（式 3），取 α_t=1−t 时权重为 1/t。关键是 Shift Operation：保留 AR 的“位置 i 的隐状态预测 i+1”移位，使扩散训练与 Qwen2.5 的预训练表示对齐（图 2）。CART 把句级时间步改成 token 级：用几何分布衡量每个干净 token 对附近掩码 token 的信息贡献（式 5），据此给各掩码位置不同权重。SFT 只对回复加掩码；推理支持任意顺序、infilling 和可调步数。

## 数据与规模

Dream-7B 沿用 Qwen2.5-7B 配置；预训练 580B token，来自 Dolma v1.7、OpenCoder、DCLM-Baseline；SFT 1.8M 指令对，训 3 epoch。对比 LLaDA 8B 的 2.3T token。

## 主结果

- 基座（表 1）：MMLU 69.5（LLaDA 65.9，Qwen2.5 71.9），GSM8K 77.2（70.9，78.9），MATH 39.6（30.7，41.1），HumanEval 57.9（32.9，56.7），MBPP 56.2（39.0，63.6）。
- 规划任务（表 1，少样本、无任务训练）：Countdown 16.0 对 Qwen2.5 6.2、LLaDA 13.2；Sudoku 81.0 对 21.0、46.0；Trip planning 17.8 对 3.6。
- Instruct（表 2）：MMLU 67.0、GSM8K 81.0、HumanEval 55.5、IFEval 62.5；MMLU 仍低于 Qwen2.5 的 76.6。
- 速度-质量（图 7，Countdown）：扩散步数取 5–20 时，Dream 在速度与质量上同时优于 Qwen2.5 7B。
- AR 初始化（图 4）：1B 模型、200B token 下，从 LLaMA3.2-1B 初始化的损失全程低于从零训练。

## 作者承认的局限

未单列 Limitations。结论只把高级后训练、长上下文和专门领域应用列为未来工作；文中也承认 MMLU、HellaSwag 等通用任务仍略低于 Qwen2.5。

## 可支撑的论点

- 用 AR 权重初始化可把扩散模型的预训练 token 需求降到 LLaDA 的约四分之一（0.6T 对 2.3T），同时在规划类任务上明显超过同量级 AR（表 1）。
- 本文认为，Dream 的规划优势不能直接归因于“扩散”：它同时换了初始化、数据配比和噪声日程；与 LLaDA 的同协议对照只能说明这套配方有效，不能分离出双向注意力的独立贡献。

## 可引用图

- 图 2（`images/368cf8eb0756f09144bf6849a90776f107954a58dd5018e1e2f73870d540048f.jpg`）：AR 与 Dream 的预测位置对比，说明 Shift Operation 如何保持与预训练权重的对齐。
- 图 3（`images/779151fbe2da547079b5466d261b428c971bca2be319846538ffcf18ebf81d16.jpg`）：CART 的 token 级噪声重排程示意，适合解释同一句内不同位置噪声不同。
- 图 7（`images/7fb1be79c96cf2992a8c09ad39f7efe23688176e3755372fbe3528082971c791.jpg`）：Countdown 上的速度-质量曲线，支撑“可调步数”这一范式差异。

## 关联

同期。它与 LLaDA 同期探索 7B 级掩码扩散，但走“复用 AR 权重”的反方向；两者常被并列作为“从零训练 vs 从 AR 初始化”的对照。
