# Dong et al. 2025 — LLaDA-MedV: Exploring Large Language Diffusion Models for Biomedical Image Understanding

- 目录：`data/mineru/Dong_2025_LLaDA_MedV_Exploring_Large_Language_Diffusion_Models_for_Biomedical_Image_Unders`
- 发表处：arXiv 预印本（2025）
- 机构：亚利桑那州立大学、克莱姆森大学、LinkedIn、圣路易斯华盛顿大学、摩根士丹利
- 类型：应用（生物医学视觉指令微调）

## 问题

生物医学 VLM 几乎都由自回归模型主导，掩码扩散 VLM 在通用域已有 LLaDA-V，但生物医学图像理解尚未验证。作者要回答：把 LLaDA 接到医学视觉指令数据上，能否在开放式视觉对话和 VQA 上站住，训练与采样环节哪些因素关键。

## 方法

以 LLaDA-8B-Instruct 为语言骨干，SigLIP2 为视觉塔，两层 GELU MLP 做投影。三阶段训练：阶段一只训投影层，用 600k 图文对齐对；阶段二端到端训语言骨干与投影层，视觉塔仍冻结，用 60k 多轮对话；阶段三在 VQA-RAD、SLAKE、PathVQA 训练集上做数据集特定 SFT。损失只在回复的掩码位置算（式 4），推理用低置信度重掩码，并支持块大小 B 的半自回归解码。

## 数据与规模

LLaDA-8B-Instruct（8B）+ SigLIP2；600k 对齐对、60k 多轮对话、三个 VQA 训练集；4 张 A100 80GB。开放式对话 L=256、B=64、Z=256；VQA 用 L=B=Z=64。

## 主结果

- 开放式对话（表 1，193 题，GPT-4.1 mini 评判）：总分 52.605，LLaVA-Med 44.750，LLaDA-V 50.738，MedVLM-R1 50.154；相对 LLaVA-Med 提升 7.855%。
- 闭式 VQA（表 2）：VQA-RAD 84.93%、SLAKE 92.31%、PathVQA 95.15%，均为表中最高；开式仅 45.60%/68.85%/31.96%，低于多数基线。
- 长度控制（表 3）：平均每答 166.6 词，LLaVA-Med 36.3 词；每词耗时 0.230 s 对 0.036 s。Z 从 256 降到 16，总分从 52.605 掉到 13.525。
- 初始化（表 4）：用 LLaDA-V 初始化并做 SFT 只有 31.123，低于从 LLaDA-8B-Instruct 出发的 52.605。

## 作者承认的局限

生成会出现 token 重复，长回复且采样步数少时更明显；回复长度 L 给总步数 Z 设了上界（Z≤L），长文本质量与算力之间存在硬取舍；开式 VQA 因缺少后训练而不具竞争力。

## 可支撑的论点

- 掩码扩散 VLM 在生物医学闭式 VQA 上可以超过同量级自回归基线，但在需要自由作答的开式题上明显落后，收益集中在答案空间受限的任务（表 2）。
- 本文认为，表 1 的开放式分数受“回复更长”影响很大：LLaDA-MedV 平均 166 词，LLaVA-Med 36 词，而 GPT 评委对详细答案更宽容；原文虽固定 L=256，却没有控制实际词数，引用 7.855% 时应同时给出长度差异（表 3）。

## 可引用图

- 图 1（`images/70579090aa7b218587c8ba1cf7d1fc5286a0138b3700291890265e2414e2acf4.jpg`）：六个医学 VLM 在开放式对话上的分模态得分，能看出 CXR/CT 上的优势。
- 图 2（`images/464205220d9547672e0b178cab8507f71171be03df5c11a1f10c0369aa8e62f6.jpg`）：LLaVA-Med、MedVLM-R1 与 LLaDA-MedV 的同一题回答对比，说明“更长、更完整”的具体形态。

## 关联

应用。它把 LLaDA 从纯文本推到生物医学多模态，属于 LLaDA-V 之后的领域化延伸；同时暴露了掩码扩散在长文本重复与开式作答上的短板。
