# Yu et al. 2026 — Revise, Don't Freeze: Sampler-Matched Training for Self-Correcting Masked Diffusion Language Models

- 目录：`data/mineru/Yu_2026_Revise_Don_t_Freeze_Sampler_Matched_Training_for_Self_Correcting_Masked_Diffusion_`
- 发表处：arXiv 预印本（正文未标注会议）
- 机构：University of California, Riverside；Microsoft
- 类型：方法（采样器 + 后训练）

## 问题

掩码扩散模型每一步都会重预测所有位置，但标准采样器一旦把 token 提交就冻结它，后续预测被丢掉，早期错误永久保留。已有改法要么先退回 [MASK]（ReMDM 在 absorbing 假设下只能如此），要么加置信度阈值、验证 pass 或可学习模块。作者问的是：既然去噪器本来就在重预测可见位置，能否直接做 visible-to-visible 修订，不加模块也不加前向。

## 方法

D3IM 把每个中间状态“从当前预测重建”而不是复制上一状态：每步对全部位置打分，保留置信度最高的 $K(t)=\lfloor Lt/T\rfloor$ 个，其余重置为 [MASK]。在离散扩散的 corrector 框架里，这相当于把保留当前 token 的权重设为 $c_t=0$，只用 $a_t$（预测）与 $b_t$（回掩码），因此同时允许 token→token 覆盖与 token→mask 降级。但直接用在原模型上会变差，作者称之为 preservation bias：模型训练时只见过真实上下文，没见过自己的错误。SCOPE 后训练模拟 D3IM 的中间状态：先随机掩码，无梯度前向采样，按置信度提交前 $\rho$ 比例（含高置信错误），再带梯度对“已提交 + 仍掩码”位置算交叉熵（式 3），真实上下文位置不计损失。掩码率取 Beta(2,2)，提交率 $\rho=0.3$，温度 1.5，以 0.5 概率退回标准 MDLM 训练。

## 数据与规模

基座 LLaDA-8B-Instruct。LoRA $r=64$、$\alpha=128$，只训注意力 q/k/v/o，50.3M 可训练参数（0.6%）；FineWeb-Edu 上 500 步，单张 A100 约 20 分钟。推理 64/128/256 步，单块半自回归，greedy；生成长度 256（GSM8K、HumanEval、MBPP）或 512（MATH-500）。

## 主结果

- 表 1，64 步：SCOPE+D3IM 对原始 LLaDA 标准解码为 GSM8K 68.3 vs 55.3、MATH-500 23.6 vs 18.8、HumanEval 29.3 vs 14.0、MBPP 30.8 vs 20.4。
- 表 1，256 步：GSM8K 73.8、MATH-500 30.0、HumanEval 34.8；MBPP 36.6 仍低于原模型 39.2，且 128→256 步饱和。
- 未训练就换 D3IM 全面变差：GSM8K 55.3→48.0，HumanEval 14.0→5.5，步数增加也补不回来。
- 图 2 右：原模型保留自己错误提交的比例 70.1%、改对 9.2%；SCOPE 后为 17.0% 与 50.2%。
- 表 3：去掉聚焦损失（改为全位置 CE）掉 10.8 分；随机提交掉 3.2 分；只做标准 MDM 继续训练为 46.2，比不训练还低。
- 表 5：SCOPE 对 D3IM 增益 +6 到 +24 分，对 ReMDM 为 −1 到 −4 分，对 Tolerator 基本中性。

## 作者承认的局限

token 级重掩码只能改单位、数字、算符这类局部错误，改不了整条推理路径；全部实验只在 LLaDA-8B 上，跨模型与更大规模未验证；SCOPE 每步要两次前向（总量仍小）；$\tau=1.5$、$\rho=0.3$ 未系统搜索；所有数字单次运行、无误差棒；缺少“单步自条件为何能泛化到 64 步”的理论解释。

## 可支撑的论点

- 冻结已提交 token 是 MDLM 推理的一个独立损失源，放开修订在数学与代码上可换回 10 分以上（表 1）。
- 采样器与训练必须匹配：同一个修订通道在原模型上有害、在 SCOPE 后有益（表 4，GSM8K-200 上 47.0→70.5）。
- 本文认为“preservation bias”这一命名的证据是压力测试而非因果分离，改对率提升也可能部分来自 LoRA 带来的额外拟合。

## 可引用图

- 图 1（`images/e861516380bf300f3f99d21c1f3128506fd5856668eb371acb8f543d13f8cabd.jpg`）：三联图把冻结、D3IM 重建、SCOPE 模拟采样三件事画在一起，是全文机制的总图。
- 图 2 右（`images/e6717bf4af92de26b3770435068187c7fd2b7022ba2acf42340573cf926b28e6.jpg`）：错误提交的保留/改对比，能直接说明模型侧障碍。

## 关联

扩展。它把 LLaDA 2.1 的 token 编辑思想拆成“采样器规则 + 匹配训练”两件可分别验证的事，与 I-DLM 的内省一致性、DOS 的依赖顺序同属“生成后还能不能改”这一支。
