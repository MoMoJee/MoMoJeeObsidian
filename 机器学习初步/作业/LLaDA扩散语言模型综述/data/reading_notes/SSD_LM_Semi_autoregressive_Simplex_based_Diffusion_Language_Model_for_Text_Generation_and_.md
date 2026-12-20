# Han et al. 2023 — SSD-LM: Semi-autoregressive Simplex-based Diffusion Language Model for Text Generation and Modular Control

- 目录：`data/mineru/SSD_LM_Semi_autoregressive_Simplex_based_Diffusion_Language_Model_for_Text_Generation_and_`
- 发表处：ACL 2023（正文为 ACL 排版与检查表）
- 机构：华盛顿大学 Paul G. Allen 学院、卡内基梅隆大学 LTI
- 类型：方法（连续单纯形扩散 + 块式生成）

## 问题

文本扩散有两个具体障碍。非自回归生成要事先固定输出长度，否则无法训练；而把 token 改写成 embedding、字符或比特后，又要求控制用的分类器与扩散模型共用同一表示空间，等于必须重训分类器。此前的 Diffusion-LM 既固定长度，又只能配自训练的分类器，因而没有在通用生成上与大模型比过。

## 方法

把 token 映射为词表上的"近似 one-hot"logits：目标词 $+K$、其余 $-K$（式 5，$K=5$），这样离散文本变成连续向量，可直接加高斯噪声（cosine schedule，式 17）。模型是双向 Transformer 编码器，输入为干净上下文 $w^{<c}$ 与加噪块 $\tilde w_t^{c:c+B}$，输出块内每个位置的原 token 分布，损失是块内逐 token 的负对数似然（式 8、9）。注意这不是 ELBO，而是给定噪声水平的条件似然。解码从纯噪声开始，每步把预测 logits 经 logits-projection（greedy / top-p sampling / multi-hot）压回近似 one-hot，再按 DDPM 形式加噪回到 $t-1$（式 14–15）。块生成完后拼进上下文，继续下一块，因此长度可变。控制时把外部分类器的梯度加到 logits 上（式 16），只要分类器共用 tokenizer 即可直接用。

## 数据与规模

主干为 RoBERTa-large（0.4B，约 GPT-2 medium 量级）。预训练数据为 OpenWebText 9B token，切成 $L=200$ 的序列；$B_{\text{train}}=25$，$T_{\text{train}}=5000$；batch 6144，AdamW，学习率 1e-4；100K 步，32 张 V100 约 6 天。预训练平均 NLL 3.87。评测：OpenWebText 留存集（1000 条上下文，各 5 个续写）、ROCStories、15 条情感提示各 20 样本。

## 主结果

- 无约束生成，长度 50（表 1）：MAUVE 97.89（sampling，top-p 0.99，$T=1000$），GPT-2 xl 最好 97.03；$|\Delta\log \text{PPL}|$ 0.14（top-p 0.9，$T=2500$），GPT-2 xl 0.54；重复率 0.16，GPT-2 系列 0.26–0.41。模型比对照小。
- ROCStories 对照 Diffusion-LM（表 2，50 提示 + 50 生成）：MAUVE 87.22 对 46.11，PPL 22.91 对 35.96。
- 控制生成，长度 50（表 3）：外部分类器准确率 94.1、内部 99.0、PPL 23.1；MuCoLa 86.0 / 27.8；GeDi 99.2 但 PPL 107.3。同为高模块化一档的 M&M LM 为 68.6（内部 93.8）/ 122.3，SSD-LM 明显更好。
- 消融与附录给出 logits 投影方式、$T_{\text{decode}}$、控制权重 $\lambda$ 的影响曲线（图 4、图 5）。

## 作者承认的局限

Limitations 小节列四条：样本效率低（每个训练样本只对 $B$ 个 token 算损失，AR 则对全长算）；解码慢（50 token 上下文生成 25 token 需 25 秒，$T_{\text{decode}}=1000$，单条不批）；$B_{\text{decode}}$ 在多次迭代中固定，未学；规模、控制种类组合与多语言都未展开。

## 可支撑的论点

- 在 0.4B、9B token 的预算下，块式半自回归扩散可以在 MAUVE、重复率上追平或超过更大的 GPT-2，同时保持可控性（表 1、表 3）。
- 把扩散定义在词表单纯形上，使现成分类器无需改造即可做测试时控制（式 16、表 3），这是 embedding 空间扩散做不到的。
- 本文认为，这篇与 LLaDA 的差别在噪声类型与长度机制：SSD-LM 是连续 logits 上加高斯噪声、按块推进；LLaDA 是离散掩码、可在整段上并行。综述引用时应把它当"块式生成的早期形态"，不要与掩码扩散的目标混为一谈。

## 可引用图

- 图 1（`images/6c59f8f69ce5ecb0a049f3fcdee02c3e7a4aafc1ebe897b3087f0cc19a4427d8.jpg`）：训练示意（$c=2$、$B=3$ 的快照），横轴 token 顺序、纵轴扩散步，方点为离散词、圆点为连续 logits，能一眼看出"块内双向、块间从左到右"。
- 图 2（`images/54fff925d807e4051c189d9752098147578b2e265db37a167252a4ca1a7af31e.jpg`）：解码流程，含 logits-projection 与分类器梯度注入的位置，适合说明控制如何嵌进采样。

## 关联

前史。它确立了"半自回归 + 块内并行"这一生成骨架；LLaDA 的块扩散采样与 MDLM 的 SAR 解码都可视为对同一问题的不同回答（LLaDA 用掩码而非高斯噪声）。
