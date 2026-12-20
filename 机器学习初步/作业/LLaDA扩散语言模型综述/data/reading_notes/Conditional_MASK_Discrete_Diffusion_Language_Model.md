# Koh et al. 2025 — Conditional [MASK] Discrete Diffusion Language Model

- 目录：`data/mineru/Conditional_MASK_Discrete_Diffusion_Language_Model`
- 发表处：arXiv 预印本（PDF 未标注会议）
- 机构：Seoul National University（IPAI、ECE）
- 类型：方法（条件文本生成）

## 问题

自回归模型受从左到右偏置限制，纠错与多样性不足；CMLM 一次预测所有掩码，缺少迭代；离散扩散能细化，却在条件生成上易退化。作者要把 MLM 的上下文能力接进扩散，避免直接拼接的退化。

## 方法

把 MLM 解释成条件马尔可夫随机场：序列概率由能量 $E_\theta(X;Y)=-\sum_l\log\phi_l$ 定义，$\log\phi_l$ 是位置 one-hot 与 MLM logits 的内积。生成每步算各位置熵，选高熵位置做 Gibbs 更新（EAGS），已定 token 不再改。训练按熵从低到高掩码（ENS），只把最低熵的 $L/T$ 个位置吸收为 [MASK]。损失用交叉熵而非 MSE，且不保留 PLM 语义空间的参数化，作者称后者压低多样性。

## 数据与规模

RoBERTa-base 作 MLM 初始化。数据包括 RocStories、Deontology、Paradetox、QQP、Quasar-T、DialogSum、18k en-de 翻译。最大长度 48 到 292；生成 5 步，每条件采 20 个候选再按 PPL 选 5 个；单张 A100，batch 256。参数量、token 与训练步数未报告。

## 主结果

- RocStories：PPL 67.3，GPT-2 为 88.5，DiffusionBERT 318.2，SEDD 273.2；SOME 0.844，LLM-c 0.87。表 2。
- 表 1（主表未标数据集，按 Paradetox 读）：PPL 109.3、MAUVE 0.811、MOS 0.97；DiffusionBERT 为 775.9/0.737/0.88，用了 2000 步。
- 多样性：VS(ngram) 4.417、VS(emb) 3.311、MOS 4.6；GPT-2 为 3.925/2.640/2.65，SEDD 为 4.746/4.063。表 3。
- 消融（RocStories）：去掉 EAGS，PPL 从 67.3 升到 1084.9；去掉 Gibbs 采样升到 1293.1；去掉预训练 MLM 则 ≥2K。表 5。
- 调度选择（Paradetox）：最高熵 PPL 112，随机 183，最低熵 1193。第 7.3 节。

## 作者承认的局限

只做文本生成，未验证 NER、词性标注等分类任务；只验证 MLM 初始化，尚未整合自回归初始化；预训练偏差会直接传播；类别采样带来大小写、标点小错，可用 MAP 或约束采样缓解。

## 可支撑的论点

- 本文认为，在 5 步生成内把条件生成 PPL 做到 109.3、MOS 0.97（表 1），“少步并行 + 熵调度”在中小规模上可行。
- 本文认为，该方法的规模停在 RoBERTa-base 级，不能直接外推到 LLaDA-8B；它支撑的是“按熵决定解掩码顺序”这一机制，而不是大规模掩码扩散的通用结论。

## 可引用图

- 图 2（`images/bdbf35039ff69dfc661612e3f4ef5c68838a16f9b5533ae267daa6ae76255766.jpg`）：训练按熵掩码、推理按熵选位置的对称流程。
- 图 1（`images/fcf3203f10c9f9677e4b79ea65cd88491c4761a5e3b87a8567904072daa23d1c.jpg`）：定位图。
- 图 3（`images/6d1a1c9c7ddf6ec99eec615921744f3fe96c7b8efb217f72504f0a0880e0bdcd.jpg`）：质量–多样性权衡散点。

## 关联

同期与应用。它与 LLaDA 同属掩码扩散，但用 MLM 初始化、规模小，重点在条件生成；对主线的作用是提供“熵调度”这一可对照的解码机制。
