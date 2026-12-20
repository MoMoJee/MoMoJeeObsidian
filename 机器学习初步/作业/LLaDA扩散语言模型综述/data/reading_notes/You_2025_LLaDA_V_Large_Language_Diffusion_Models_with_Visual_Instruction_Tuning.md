# You et al. 2025 — LLaDA-V: Large Language Diffusion Models with Visual Instruction Tuning

- 目录：`data/mineru/You_2025_LLaDA_V_Large_Language_Diffusion_Models_with_Visual_Instruction_Tuning`
- 发表处：原文未标注会议信息（arXiv 预印本版式）
- 机构：中国人民大学高瓴人工智能学院、北京市重点实验室、蚂蚁集团
- 类型：方法（纯扩散多模态理解模型）

## 问题

把扩散模型接进多模态大模型有两条旧路：用自回归模型提供语言能力，或者用语言能力较弱的离散扩散。前者不是纯扩散，后者效果差。LLaDA 已在 8B 规模接近 LLaMA3-8B-Instruct，但它在多模态理解上的能力没有验证过，训练目标、注意力、推理流程都还没为多轮图文对话改过。

## 方法

语言塔用 LLaDA-8B-Instruct，视觉塔用 SigLIP2-so400m-patch14-384，中间接随机初始化的两层 MLP，把视觉特征投到词嵌入空间。关键在掩码方式：**视觉 token 不参与加噪**。图像经视觉塔与投影后得到连续特征 $v$，与两轮 prompt $p_0^1,p_0^2$ 一起作为干净条件拼进序列；训练时只对两轮回复 $r_0^1,r_0^2$ 按同一噪声水平独立加 [M]，损失只在这些被掩位置计算并乘 $1/t$（式 1）。也就是说，视觉与文本并不是“一起被掩码”：视觉始终可见，只有文本回复被掩，双向注意力让被掩位置读取整幅图与全部对话。作者对比了对话因果掩码与无掩码（双向）两种注意力，选双向。推理从全 [M] 的回复开始，每步预测全部掩码位置，再按 $s/t$ 比例用低置信度策略重新掩码。

## 数据与规模

三阶段：Stage1 只训投影层，用 LLaVA-Pretrain 558K；Stage2 全模型训练，先 10M 单图数据（MAmmoTH-VL SI），再约 2M 单图/多图/视频混合；Stage3 用 VisualWebInstruct 900K 推理数据，再与 3M 混合数据做平衡推理训练。batch 64–256，最大长度 8192/16384，语言塔学习率 $1\times10^{-5}$。对照模型 LLaMA3-V 用同一套流程，只换语言塔。

## 主结果

- 表 2（知识/数学）：MMMU 48.6、MMMU-Pro 35.2（standard）/18.6（vision）、MMStar 60.1、MME 491/1507、SEED-image 74.8、MMB 82.9、MathVerse 28.5、MathVista 59.7；正文称 9 项中 6 项超过 LLaMA3-V，MMStar 与 Qwen2-VL 的 60.7 基本持平。
- 表 3（图表/文档/视频）：MuirBench 48.3 对 LLaMA3-V 47.4、MLVU 59.5 对 57.5、VideoMME 56.1 对 55.8；AI2D 77.8 对 81.1、RealworldQA 63.2 对 66.0，图表与真实场景偏弱。
- 图 3：与 LLaMA3-V 同流程、同数据规模比较，MMMU 与 MMMU-Pro 上 LLaDA-V 的扩展曲线更陡；仅用 1M 样本的 LLaDA-V 在 MMMU-Pro 上超过用 9M 样本的 LLaMA3-V（第 4.2 节）。
- 表 4：双向注意力在 12 项中 7 项更好，MuirBench 33.88 对 28.69 差距最大，MME 反而略低。

## 作者承认的局限

Limitations 明写一条：图像处理沿用切块加缩放再拼接特征的做法，高分辨率下效率与表征精度不如 Qwen2-VL 的原生动态分辨率。Broader Impacts 另提到模型仍可能产生幻觉。

## 可支撑的论点

- 纯扩散的语言塔在图文理解上可以超过同数据、同流程的自回归对照，优势集中在多学科知识与数学推理，劣势在图表/文档与真实场景（表 2、表 3）。
- 本文认为，LLaDA-V 的“多模态”只发生在输入端：视觉特征始终干净，扩散过程完全在文本回复上进行，因此它验证的是“扩散语言模型能否读图”，不是“图像 token 能否被扩散生成”；这一点常被误读为统一多模态扩散。

## 可引用图

- 图 2（`images/2573aef91a1929769939997d127a3182acb8eca48dede3d3d38ad6d0b2e2deac.jpg`）：三联图对照自回归训练、LLaDA-V 训练（图像与 prompt 不掩、只掩回复）与推理（从全掩回复迭代去掩），是说明掩码边界最合适的图。
- 图 3（`images/56db5eb8ea335fc5459678c1e6e87385c20ee5d4d031238b16d7c8080dbf632c.jpg` 等 6 张，如 `images/70411974588b3c7c6c2f6d73a6c3e73be52f3566e918cf52c665a2722a406008.jpg`）：六项基准的数据扩展曲线。

## 关联

扩展。它是 LLaDA 主线上的官方多模态延伸，与 MMaDA 同期但路线不同：MMaDA 把图像离散化后一起做掩码扩散，LLaDA-V 只把视觉当条件。Xu 2026 的 EDAR 正是针对它暴露的注意力汇问题。
