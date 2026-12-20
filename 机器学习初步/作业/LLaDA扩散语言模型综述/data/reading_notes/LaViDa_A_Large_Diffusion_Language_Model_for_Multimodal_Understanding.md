# Li et al. 2025 — LaViDa: A Large Diffusion Language Model for Multimodal Understanding

- 目录：`data/mineru/LaViDa_A_Large_Diffusion_Language_Model_for_Multimodal_Understanding`
- 发表处：原文未标注（预印本格式）
- 机构：UCLA、Panasonic AI Research、Adobe Research、Salesforce Research
- 类型：方法（多模态系统）

## 问题

主流视觉语言模型几乎都建立在自回归语言模型上：一次前向只出一个 token，延迟与输出长度绑定；从左到右提交也让它难以处理需要全局协调的任务，比如每行开头音节固定的诗、固定字段的 JSON 抽取、文本填空。离散扩散的并行解码与双向注意力正好对这两点有用，但把扩散模型接到视觉输入上会遇到三个具体障碍：训练只学被掩码的 token，图文任务里关键答案词常常没被掩掉；没有 KV cache，几百个视觉 token 每步重算；线性解掩码日程在低步数时质量掉得快。

## 方法

视觉侧沿用 LLaVA 式结构：768² 图像切四块 384²，加一张 384² 全图，共五视图，SigLIP-400M 各出 27² 个 embedding，2×2 平均池化压到 980 个 token，再经 MLP 投到扩散语言模型。语言侧用 LLaDA-8B 或 Dream-7B，非因果注意力，损失只在掩码位置（式 2）。互补掩码为同一条答案造两个不相交的掩码版本，共享视觉编码，使所有 token 都进入损失，缓解答案关键词被漏掉。Prefix-DLM 是纯推理技巧：视觉与提示 token 只互看，答案 token 可看全部，于是前缀 KV 能缓存，双向上下文仍保留。采样用 $\alpha=1/3$ 的凸日程（式 3），前期多解掩码。

## 数据与规模

两阶段：stage-1 只用 558K 图文对训投影层；stage-2 用 1M 视觉指令数据全参联合训练。另做 stage-3：19.2K 条从 VL-Rethinker-7B 蒸馏的 CoT 得到 LaViDa-Reason；用 20% stage-2 数据加 FIM 训练得到 LaViDa-FIM。推理默认生成长度 $L$ 等于 AR 基线所用长度，$K=L$（NFE=100%）。

## 主结果

- 表 1：MMMU 43.3（LLaVa-1.6 35.1、Open-LLaVA-Next 37.4）；MathVista 44.8（34.4／41.8）；MathVerse 27.2（14.3／14.6）；MathVision 20.4（12.8／14.1）；ScienceQA 80.2（73.2／78.3）。
- 表 1（OCR）：TextVQA 56.3 对 64.9／61.7，DocVQA 59.0 对 74.4／69.9，ChartQA 64.6 对 54.8／69.7，InfoVQA 34.2 对 37.1／36.7，OCR 整体落后。
- 表 2b（100 条诗歌补全）：LaViDa 与 LaViDa-FIM 的句级／样本级约束满足都是 1.00／1.00，LLaVa-1.6 为 0.41／0.37，Qwen2.5-VL-7B 为 0.45／0.16。
- 表 3a：NFE=100% 时 Prefix-DLM 的 CIDEr 117.3、延迟 1.93 s，全注意力为 121.0、7.65 s（最多 3.9×）；NFE=50% 时 114.8／1.23 s，已快于 Open-LLaVA-Next 的 111.8／1.71 s。
- 表 3b：低步数下凸日程占优，NFE=25% 时 $\alpha=3^{-1}$ 得 101.1，linear 只有 84.9；MathVision 在 NFE=50% 时 21.05 对 16.12，高约 30%。
- 表 4a：加互补掩码后 ScienceQA 48.74→81.49，MMMU 38.56→41.78，训练时间 8.2→8.9 小时。

## 作者承认的局限

规模：与同尺寸但数据更多的 LLaVa-OneVision、Qwen2.5-VL 仍有明显差距，扩散是否随模型与数据继续扩展尚未验证。OCR：平均池化压缩视觉信息导致细节损失，而不用池化会得到 3645 个 token，超出 LLaDA 的 4096 与 Dream 的 2048 上下文；尝试 rope 扩展效果有限，Dream 扩到 4096 后在 needle-in-a-haystack 上只有 72.4，低于 LLaDA 的 91.6 与 Llama-3-8B 的 95.4。

## 可支撑的论点

- 在图文数据与参数规模相近的条件下，扩散 VLM 可以在 MMMU、MathVista、ScienceQA 上超过 AR 基线（表 1），说明双向去噪目标能支撑多模态理解。
- 双向注意力把行级、格式级约束的满足率从不足 50% 提到 100%（表 2b），这是 AR 解码结构上难做到的事。
- 本文认为，表 1 的 OCR 落后与表 4b 的分辨率消融指向同一原因（视觉 token 被压缩），因此“扩散 VLM 全面对标 AR”不成立，优势集中在需要全局约束与低步数采样的场景。

## 可引用图

- 图 2（`images/df420a28df28b94106d89675358e6d7db51fa8b5e7ab48e0031f11132fc7b911.jpg`）：视觉编码与扩散去噪两条通路的整体结构。
- 图 3（`images/2b71356f8b9f6a7f45326359bc4c88d995e79c5a35faa5e96856b36cad4bf61d.jpg`、`images/6fe8eeb21488d6134b6d760b7df95b9bee74cb2260e15674a0bda4ec29560468.jpg`）：互补掩码与 Prefix-DLM 注意力遮罩，两张小图把训练效率与缓存机制讲清。
- 图 4b（`images/249f271193e27753a5f3747aa57f9e54e8206c3a4527a9f075b5b8f0d15c8c93.jpg`）：COCO 上延迟与 CIDEr 的折线，说明步数可调的速度—质量前沿。

## 关联

扩展。它把 LLaDA／Dream 从纯文本推到视觉指令跟随，同时用互补掩码、Prefix-DLM、日程平移三项改动回应扩散在多模态上的工程缺口，是主线最重要的一次跨模态外推。
