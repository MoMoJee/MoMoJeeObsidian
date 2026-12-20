# Xu et al. 2026 — Fixing Semantic Blind Spots in Anchor Tokens of dMLLMs

- 目录：`data/mineru/Xu_2026_Fixing_Semantic_Blind_Spots_in_Anchor_Tokens_of_dMLLMs`
- 发表处：原文未标注会议信息（PDF 无会议页眉）
- 机构：香港中文大学、香港大学、上海交通大学自动化与感知学院
- 类型：应用（诊断 + 免训练解码干预）

## 问题

扩散多模态大模型（LLaDA-V、LaViDa）仍会产生与图像不符的内容。作者在 MSCOCO 的 1000 个样本上追踪注意力，发现两个叠加的机制：文本 token 对普通图像 token 的注意力极低，信息几乎都压到 image_newline 这些语义锚点上，形成注意力汇；而双向注意力同样受 RoPE 长程衰减约束，锚点更偏向扁平序列中靠后的 tile token，对靠前的缩略图 token 几乎不看，形成“语义盲点”。

## 方法

提出 Extrinsic Distance-Aware Regularization（EDAR），不改权重、不加训练。做法是在每个注意力头的 key 空间右侧拼接一个静态矩阵 $R\in\mathbb{R}^{N\times M}$，$R_{i,k}^{(h)}=-\mu_h (k+1)\lambda_i$，$0\le i<N$、$0\le k<M$（式 2）。$\mu_h=2^{-8(h+1)/H}$ 沿用 ALiBi 式的逐头几何尺度，$\lambda_i=\alpha+\frac{i}{N-1}(\beta-\alpha)$ 随查询位置线性增长，默认 $\alpha=0.01$、$\beta=10$、$M=N$。softmax 在 $N+M$ 维上做，再切回前 $N$ 列（式 5）。效果是把多余概率质量卸载到外部 sink，并且卸载强度随位置递减，等价于给靠前位置更强的前景偏置。作者用 softmax 配分函数的几何级数说明 $\partial Z_{\mathrm{reg}}/\partial i<0$（式 6–8）：早位置卸载多、晚位置释放回真实 key，从而把注意力摊平到整幅图。

## 数据与规模

在 LLaDA-V（LLaDA-8B 语言塔）与 LaViDa-D / LaViDa-L 上实验，训练规模未报告。评测：POPE（MSCOCO，Random/Popular/Adversarial）、CHAIR（long/short），以及 ai2d、ScienceQA、MMMU、MMStar、SEED、MMB 等通用基准。对照为把 CCA、MCA、Farsight 移植到 LLaDA-V，另有 DoPE。开销在单张 RTX PRO 6000 上测。

## 主结果

- 表 1（POPE）：平均 Acc 87.23、F1 87.38，基线 LLaDA-V 为 86.96/85.83；Adversarial 子集 84.77/84.36 对 85.27/84.26，F1 只小幅领先，Acc 反而略低。
- 表 2（CHAIR）：short 描述 $C_S$ 11.2、$C_I$ 4.3，基线 17.4/6.8，优于 Farsight 的 13.6/5.5；long 描述 $C_S$ 25.4 对 30.0。
- 表 3：ai2d 80.6（基线 77.8）、MMStar 62.2（60.1）、MMB 84.5（82.9）、SQA 89.74（88.89）；CCA/MCA 这类改位置编号的方法在通用基准上大幅掉点（如 ai2d 61.3、62.7）。
- 表 5：$N=1674$ 时延迟 148.4→173.2 ms/token（1.16×）、显存 26.1→27.0 GB；$N=3888$ 时 267.2→371.7 ms（1.39×）、38.2→42.2 GB。

## 作者承认的局限

Limitations 明写：推理时构建外部矩阵并与 key 拼接，softmax 维度变大，带来延迟与显存开销，长序列更明显；作者把融合核优化留作未来工作。消融还显示性能对 $\beta$ 敏感，$\beta=10$ 最好，5 与 15 都变差（表 4）。

## 可支撑的论点

- 扩散多模态模型的幻觉可以定位到具体注意力路径：image_newline 锚点吞掉注意力预算，RoPE 衰减又让锚点漏掉缩略图前段（图 1、第 3.2 节）。
- 本文认为，EDAR 的收益主要来自“不改位置编号”这一点：它与 CCA/MCA 的差别不在幻觉指标，而在通用基准不掉点，这为“扩散模型的双向注意力可以用连续偏置而非重排位置来修”提供了证据（表 3）。

## 可引用图

- 图 1（`images/d2ae9ec72606a40c99a9c9372b39f37e55eb5d2e43587f731d3f078b3c942c30.jpg`、`images/6fb8345d4ee424e8350f7696de12715f383255d47f9b1a2c627a70f1ecaf9710.jpg`、`images/1de22bf151001a14c5c7ecb1540f6550d814d02ae1a8bbc8ef8955ce1202077c.jpg`、`images/db697f14909b6f6fcdb493bf7cfd0f723c74ba63d8255bdeb96e075bfd206a0b.jpg`）：四联信息流图，(a)(b) 是文本←视觉的注意力汇，(c)(d) 是缩略图与 tile 的不均衡。
- 图 3（`images/91786bc9966df243f1ffc41da49c5ce6fde8245bb1cc5450f6ff09abbad1c085.jpg`）：key 空间拼接与切回的结构图。

## 关联

应用。它把 LLaDA-V 当作诊断对象，属于对扩散多模态主线的机制性批评与后处理修补；与 MMaDA 这类改训练的工作互补，一个动注意力，一个动目标函数。
