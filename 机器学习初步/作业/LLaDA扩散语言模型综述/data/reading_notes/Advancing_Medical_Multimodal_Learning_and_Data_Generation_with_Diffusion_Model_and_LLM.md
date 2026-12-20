# Zhong（年份未标注）— Advancing Medical Multimodal Learning and Data Generation with Diffusion Model and LLM

- 目录：`data/mineru/Advancing_Medical_Multimodal_Learning_and_Data_Generation_with_Diffusion_Model_and_LLM`
- 发表处：扩展摘要/研究计划（原文未标注会议）
- 机构：宾夕法尼亚州立大学
- 类型：应用（研究计划）

## 问题

电子病历（EHR）包含结构化编码、临床文本、医学图像和不规则的就诊间隔，现有 GAN 与 VAE 难以刻画就诊之间的时间依赖。扩散模型改善了合成数据的保真度，但多数工作仍限定在任务特定场景，多模态生成多为一对一或二对一的组合，无法覆盖 EHR 的全部模态。

## 方法

本文是研究计划，没有提出新的训练目标。正文总结了两项已有工作：MedDiffusion 在训练时生成合成病人数据，用 step-wise attention 建模就诊之间的隐藏关系，服务健康风险预测；EHRPD 用 time-aware visit embedding 与 predictive denoising diffusion probabilistic model（P-DDPM）预测下一次就诊，并把时间间隔估计纳入扩散过程。未来目标是做一个统一模型，同时生成 EHR 编码、临床笔记、医学图像和连续传感器读数。

## 数据与规模

未报告参数量、训练 token、算力、数据集与评测表。文中只出现“14 个基线”，未说明列表与指标。

## 主结果

- 原文没有实验表。Previous Work 只称 MedDiffusion “显著超过 14 个基线”，没有给出数据集、指标与数值。
- 摘要称 EHRPD 在 fidelity、privacy、utility 上优于现有方法，正文同样没有数值。
- 未来工作计划覆盖 4 类模态（EHR codes、clinical notes、medical images、continuous readings），并指出通用域多模态模型难以直接迁移到医学数据。
- 本文认为，这些表述只能说明研究方向，不能作为性能证据。

## 作者承认的局限

没有 Limitations 小节。Future Work 明确写到，现有方法局限在一对一或二对一的模态组合；通用域模型与医学模态之间的对齐更细微，直接迁移困难。

## 可支撑的论点

- 医学 EHR 扩散仍以任务特定、少模态生成为主，跨模态统一生成尚未完成（Future Work）。
- 本文认为，这篇文献与 LLaDA 主线没有直接关系，只能作为扩散模型在医疗数据生成中的应用背景；引用时不应把它当作 dLLM 或多模态大模型的方法证据。

## 可引用图

原文没有图，目录下也没有 `images/` 文件夹，无法提供机制图。

## 关联

应用。主题是 EHR 扩散生成，与 LLaDA 的掩码扩散语言模型主线弱相关。
