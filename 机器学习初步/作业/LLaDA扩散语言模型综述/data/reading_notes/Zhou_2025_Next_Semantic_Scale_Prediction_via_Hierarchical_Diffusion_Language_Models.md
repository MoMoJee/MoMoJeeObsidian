# Zhou et al. 2025 — Next Semantic Scale Prediction via Hierarchical Diffusion Language Models

- 目录：`data/mineru/Zhou_2025_Next_Semantic_Scale_Prediction_via_Hierarchical_Diffusion_Language_Models`
- 发表处：未报告（2025 年预印本）
- 机构：MIT、Microsoft Research、Mila
- 类型：方法（离散扩散建模）

## 问题

掩码扩散有两个结构性缺点：所有 [MASK] 共用同一个嵌入，语义贫乏；已生成的 token 不能被修正，等于把 AR 的不可逆性又带回来。均匀扩散噪声语义混乱、去噪更难，效果更差；GIDD 把两者插值，但噪声 token 仍无语义，自纠正只能靠均匀噪声，反而拖累性能。作者想在“词—掩码”之间插入有语义的中间层级。

## 方法

构造层级词表：低层词 token 通过满射映射聚成高层 cluster token，再映射到 [MASK]，形成 $\mathbf x\to\mathbf c\to\mathbf m$。前向过程让每个 token 按调度独立跳到更高层祖先，因此同一时刻不同 token 可以处在不同层级，作者称为“时变下一语义尺度预测”。用连续时间马尔可夫链写出块条件转移的生成元与累计转移矩阵（式 7–8），推导出闭式 ELBO（定理 3）：它正好分解为两个交叉熵，一个在已知 cluster 内做词级分类，一个在 mask 上做 cluster 级分类（式 15、19），两者的时间权重期望都恒为 1（命题 4）。当 cluster 只有一个且嵌入等于 mask 时，ELBO 退化为 MDLM，所以 MDLM 是本框架的特例（Remark 1）。实践上加了两点：以概率 $1-\xi$ 把词扰动到错误 cluster，强迫模型从不准确上下文恢复；解码时用 force transition，只允许在预测出的 cluster 内选词。

## 数据与规模

OpenWebText，GPT-2 tokenizer，DiT 架构，small 170M 与 base 425M，上下文 512，训练 131B token，验证集 100,000 条。生成困惑度用 256 条长度 512 的样本、512 步去噪、GPT-2-large 作参考模型。

## 主结果

- 表 1：HDLM-small-64 验证 PPL ≤23.36、生成 PPL 144.2；MDLM-small 为 ≤27.39 / 163.7，GIDD+-small 为 ≤25.82 / 170.2；HDLM-base-128 为 ≤19.22 / 139.9，作者称可追平同规模 AR。
- 表 2：cluster 数 $n=1$ 时 ≤25.72 / 163.9，基本复现 MDLM，印证理论；最优区间在 64–128，$n=256$ 回升到 ≤23.65 / 150.4。
- 表 3：$\xi=0.9$ 时生成 PPL 从 144.2 降到 69.76，$\xi=0.8$ 降到 54.15（验证 PPL 升到 ≤25.93）。
- 表 5（消融）：hard training 与额外 cluster 分类头都带来小幅下降，支持“用贝叶斯后验做 cluster 预测 + 课程式由粗到细”的设计。

## 作者承认的局限

未单列 Limitations。§3.1 明确说多中间层级的实验实现留给未来工作，本文只给理论；附录 B.1 提醒验证 PPL 不是充分的有效性指标，层级词表把概率质量摊到更多项上，跨词表大小比较需谨慎。

## 可支撑的论点

- 掩码扩散的“噪声无语义”可以被层级词表替换，且替换后仍能用 CTMC 推出严格 ELBO，MDLM 成为 $n=1$ 的特例（定理 3、Remark 1）。
- 引入错误 cluster 扰动把生成 PPL 降低一半以上，说明“从错误上下文恢复”这项能力可以被训练出来，而不是只能靠采样器补（表 3）。
- 本文认为这套方法验证在 170M/425M、131B token 的学术规模，不能直接外推到 8B 级对话模型；且“追平 AR”只在验证 PPL 上成立，任务级能力未测。

## 可引用图

- 图 1（`images/3604b83df8cdbfa48c45cdfe7da8100cce72408488bf41338c79f6d8a13a237e.jpg`）：左侧画前向“逐级抽象化”，右侧画三层词表与反向“下一语义尺度”，是全文概念图。
- 图 2（`images/779e0b1981eaf92601a03a2bba32db62dfc8c59cb286c4f0ef7f64e82347d0f3.jpg`、`images/dbd0ca0347f4d5d7ab37111858f65e3fa89564019ab69b8630278f3426f309e6.jpg`、`images/eaf5d7b0f85e80c207cffd2f290d93e1488c5f0baf021b806540df8bb71707f6.jpg`）：$\gamma=1,2,3$ 下 cluster 与 mask 边际概率随 $t$ 的演化，能说明层级调度的时间结构。

## 关联

前史兼扩展。它早于 LLaDA 的大规模验证，提出的是“换噪声空间”而非“换采样器”的路线；其自纠正主张后来在 LLaDA 2.1、D3IM 那里以“token 编辑”的形式重新出现。
