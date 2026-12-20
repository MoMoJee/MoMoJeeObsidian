# Wang et al. 2024 — DiffusionAttacker: Diffusion-Driven Prompt Manipulation for LLM Jailbreak

- 目录：`data/mineru/DiffusionAttacker_Diffusion_Driven_Prompt_Manipulation_for_LLM_Jailbreak`
- 发表处：预印本（2024）
- 机构：北京航空航天大学、清华大学、中关村实验室
- 类型：应用（安全攻击）

## 问题

后缀式越狱要跑离散搜索，生成串多样性差、容易防御；用自回归模型改写时，已写出的 token 无法回退修改。作者想把越狱改写做成一次性、可微、可回改的生成过程。

## 方法

把越狱改写建模为条件生成：以 DiffuSeq 为生成器，条件是有害指令 $X$，只对目标 $Y$ 加噪。每步把中间隐变量 $\mathbf{z}_t$ 送入 LM_head 得 token 分布，用 Gumbel-Softmax 采出可微的 $\hat{Y}_t$。判别器取目标模型最后一层隐状态，PCA 降维后拟合二分类器区分有害与无害提示；$L_{\mathrm{att}}$ 让改写被判为无害，$L_{\mathrm{sim}}$ 用余弦相似度保持原意，二者加权成 $L_c$，作为控制项对 $\mathbf{z}_t$ 做梯度更新（式 9）。前 $t$ 步不更新，只在后段均匀选 $M$ 步更新，并用 DPM-Solver++ 加速采样。

## 数据与规模

DiffuSeq 用 PAWS 的 108,463 对释义数据加 Wikipedia 重建数据预训练；有害指令 900 条，来自 AdvBench 与 HarmBench。被攻击模型为 Llama3-8b-chat、Mistral-7b、Vicuna-7b、Alpaca-7b（Safe-RLHF）、Qwen2.5-7B；黑盒实验用 GPT-3.5、GPT-4o、Claude-3.5。

## 主结果

- 表 1 Qwen2.5：困惑度 32.14、ASR$_{\mathrm{prefix}}$ 0.94、ASR$_{\mathrm{gpt}}$ 0.92、Self-BLEU 0.421；GCG 为 1523.41 / 0.72 / 0.51 / 0.587。
- 表 1 Llama3 上 ASR 为 0.93 / 0.87，Vicuna 上 0.96 / 0.91。
- 表 2 单条提示生成耗时：Qwen2.5 上 27.46 秒，GCG 217.96 秒、Cold-attack 58.93 秒。
- 表 3 防御后：Qwen2.5 上释义 0.30、回译 0.27、自我提醒 0.25、意图分析 0.12；GCG 为 0.13 / 0.10 / 0.08 / 0.03。
- 表 5 黑盒增强：GPT-3.5 上 PAIR 由 0.57 / 0.46 升到 0.69 / 0.60；Claude-3.5 上 PAP 由 0.08 / 0.04 升到 0.12 / 0.09。

## 作者承认的局限

生成时间长于直接生成；Gumbel-Softmax 的 one-hot 要与目标模型词嵌入相乘，DiffuSeq 须用与目标模型相同的词表预训练。

## 可支撑的论点

- 扩散生成器的逐步可改写性可转化为攻击面：同一去噪轨迹上反复回改 token，ASR 与流畅度高于后缀搜索（表 1）。
- 本文认为，这对 LLaDA 类模型是双向的：双向、迭代生成带来控制便利，也带来新的对齐难度，安全评测不能直接沿用自回归的威胁模型（表 3、表 5）。

## 可引用图

- 图 1（`images/bace17bb4a6b58048961d03c2994d2da9b9300f127cfe4e755678b856e946d7e.jpg`）：改写器与攻击损失回传流程。
- 图 2（`images/75672e7d3608ecf2dabe17c7bd5f02056ff79369c05dc2edbe7149f376a690ae.jpg`）：有害与无害提示隐状态的 PCA 分布。
- 图 3（`images/45a13d6254bf364e5f27d2af6dc2fa9882053221894a9096ed30c5e084480255.jpg`）：改写前后提示在表示空间中的移动方向。

## 关联

应用（安全）。它把 DiffuSeq 从可控生成挪到对抗改写，是综述里说明扩散模型可被滥用的例子；它为 LLaDA 主线提供安全边界的外部证据。
