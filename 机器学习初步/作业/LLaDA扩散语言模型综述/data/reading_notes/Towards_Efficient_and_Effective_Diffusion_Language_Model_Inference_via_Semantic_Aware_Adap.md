# Li et al. — Towards Efficient and Effective Diffusion Language Model Inference via Semantic-Aware Adaptive Denoising

- 目录：`data/mineru/Towards_Efficient_and_Effective_Diffusion_Language_Model_Inference_via_Semantic_Aware_Adap`
- 发表处：未报告（预印本，正文未标年份）
- 机构：东北大学计算机科学与工程学院、广州大学网络空间先进技术研究院
- 类型：方法（推理加速）

## 问题

扩散语言模型每个去噪步都要对全序列做注意力与前馈，主要开销在 FFN。Fast-dLLM 用固定置信度阈值（如 0.9）跳过“已收敛”token，但标量置信度与语义收敛不同步：约 15–20% 的有效计算落在“停滞区”，最多 43.75% 已语义稳定的 token 没被及时识别；错过最佳解码时机的 token 还会出现峰值后置信度下降。

## 方法

把 token 选择从阈值过滤改成聚类。按当前置信度排序，取最高者作高置信质心、第 $K+1$ 名作边界质心（$K$ 约序列长度的 15%），是一次确定性初始化，不是迭代 K-means。每个 token 取最近 3 步置信度组成三维轨迹向量 $\mathbf{v}_{t,i}$（式 8），按它到两质心的平方欧氏距离比 $\mathcal{D}(i)$ 判定：小于 1 即靠近高置信质心，冻结该 token，后续步不算 FFN（式 9）。执行时用 Gather-GEMM-Scatter 把活跃 token 压成连续张量。

## 数据与规模

LLaDA-8B、Dream-7B、UltraLLaDA 三个骨干；GSM8K、MBPP、HumanEval、CNN/DM、LongBench、GPQA；另有多模态实验。A800，去噪步数 Dream 64、LLaDA 100，无需训练。

## 主结果

- 表 1（LLaDA-8B）：GSM8K 准确率 72.50，原始全计算 72.60；平均加速 4.65×，Fast-dLLM 为 2.71×；吞吐 131.1 对 94.4 token/s。
- 表 1（Dream-7B）：GSM8K 73.50，与 Fast-dLLM 持平；平均加速 3.87×。
- 表 2（UltraLLaDA 长上下文）：SAMSum 上 73.12×，Fast-dLLM 46.30×；平均 41.3×；GovReport ROUGE-L 22.84，原始 22.91。
- 表 3：$K=15\%$ 时准确率 72.51、4.65×；$K=25\%$ 时 71.55、5.21×。
- 表 8：LLaDA-V 平均 4.42×，MathVista 59.39（原始 59.76）。

## 作者承认的局限

目前是 PyTorch 研究原型，没有 kernel 融合或 vLLM 集成，报告的吞吐是保守下界；只减少 FFN 冗余，骨干本身的二次注意力复杂度 $O(L^2)$ 仍在。

## 可支撑的论点

- 固定置信度阈值会系统性漏掉语义已稳定的 token，单靠调阈值无法同时拿到速度与质量（图 1）。
- 用置信度轨迹的相对几何位置替代绝对阈值，可在 GSM8K 不掉点的情况下把平均加速从 2.71× 提到 4.65×（表 1）。

## 可引用图

- 图 1（`images/ab9a7b5ab8886c5c44bc6318ffd6ad37dec5697cfedeecc9c27910544682e6a9.jpg`、`images/a260d71dd8d232a8a2dbc33e4ecf013391787f1b0130bd451175436f427946a9.jpg`）：置信度分布与两条典型 token 轨迹。
- 图 3（`images/8e4181349ca72b6bd4ab152e4c46d171531fa1ab501c2faf83a9479d905fa785.jpg`）：固定阈值与秩感知聚类流程的对照。
- 图 4（`images/52c50e0a4b2d2872365cdf2a31d43083762abfc71d99e6486314a9968c96c2a8.jpg`）：GSM8K 上活跃 token 数随步数的收敛曲线。

## 关联

扩展。属 LLaDA 推理加速一支（与 Fast-dLLM、dKV-Cache 同线），把“置信度阈值”这一常用假设拆开检验。

