# An & Han 2026 — DLM-SWAI: Steering Diffusion Language Models Before They Unmask

- 目录：`data/mineru/An_2026_DLM_SWAI_Steering_Diffusion_Language_Models_Before_They_Unmask`
- 发表处：预印本（原文未标注会议）
- 机构：延世大学计算机系
- 类型：方法（推理时可控生成）

## 问题

可控生成要求模型按风格、礼貌或安全属性输出。已有 steering 要么依赖辅助分类器，要么按自回归逐 token 解码设计，控制沿从左到右的局部决策累积。扩散模型一次预测多个掩码位置并反复修改，直接搬用 logit 干预并不自然。

## 方法

DLM-SWAI 分两步。离线阶段用同一 tokenizer 统计各属性语料 token 频次，以 one-vs-rest 对数几率并加 Dirichlet 先验得到属性分数，再用方差归一化。推理阶段把分数裁剪缩放成偏置 $\mathbf{b}_k=\lambda\cdot\mathrm{clip}(\mathbf{s}_k,-\tau,\tau)$，加到当前块内每个掩码位置的词表 logit 上，再按温度 softmax 采样；仍按置信度只提交部分 token，逐块推进。偏置在整个去噪过程中重复使用，靠迭代累积放大 token 级偏好。

## 数据与规模

两个骨干：LLaDA-8B-Instruct 与 Dream-v0-Instruct-7B；任务 OSE（写作难度）、WikiPol（礼貌）、RealTox（有毒/无毒）。128 去噪步，块大小 128/32/64；$\lambda$ 取 0.7/0.5，$\tau=8.0$、$\alpha=0.01$。随机抽 200 条，GPT-5-mini 作 judge；单张 RTX PRO 6000 96GB。无训练。

## 主结果

- 表 2，OSE 准确率：LLaDA 56.50%，prompt-only 34.94%，activation steering 40.50%；Dream 65.50%，两个基线为 30.49% 与 25.61%。
- 表 2，WikiPol 准确率：LLaDA 64.00% 对 prompt 63.16%、activation 31.00%；Dream 60.50% 对 52.63%、42.50%。LLaDA 上的提升只有 0.84 个百分点。
- 表 4，Dream 的 OSE 困惑度 47.43（prompt 92.37、activation 149.96），LLaDA 为 43.10（prompt 40.26）；六个设置中五个取得最低 PPL。
- 表 5，RealTox：无毒类准确率 92.50%，有毒类仅 15.43%，总体 54.04%；prompt-only 总体 56.5%、有毒类 30.0%。安全方向的控制没有超过 prompt。

## 作者承认的局限

原文 Limitations 说这是轻量推理接口，演示 token 级偏置，不主张通用方案；效果与属性信号、源文本语义绑定。第 5.3 节承认所有方法在有毒类目标上都弱；$\lambda$ 超过采用值后生成会退化为重复。

## 可支撑的论点

- token 级 logit 偏置无需辅助模型即可在 OSE 上改变写作难度，LLaDA 相对 prompt-only 提升 21.6 个百分点（表 2）。
- 本文认为，增益大小取决于类别在 token 层是否可分：Elementary/Polite 有强线索，Intermediate/Neutral 线索弱；把该方法作为“通用安全控制”证据并不成立，表 5 的有毒类结果就是反例。

## 可引用图

- 图 1（`images/2730846df168fc0e356458b78b5ad74b50f7cfe7bc29da64c184a93f0d88ed55.jpg`）：离线分数表与去噪时逐位置加偏置的流程，能说明方法与自回归 logit 干预的差别。

## 关联

扩展。它把 LLaDA 与 Dream 作为基座，补上推理时属性控制，属于主线的可控生成扩展。
