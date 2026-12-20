# Amin et al. 2025 — Why Masking Diffusion Works: Condition on the Jump Schedule for Improved Discrete Diffusion

- 目录：`data/mineru/Why_Masking_Diffusion_Works_Condition_on_the_Jump_Schedule_for_Improved_Discrete_Diffusion`
- 发表处：arXiv 2506.08316（预印本；PDF 生成于 2025-06）
- 机构：纽约大学
- 类型：方法（含理论分析）

## 问题

离散扩散里，前向过程最简单、只把 token 变成 mask 的掩码扩散，效果却稳定好于引入图像、文本或蛋白先验的结构化前向过程。已有工作多把原因归为吸收态或训练目标，缺少对“为什么 masking 赢”的机制解释，也就无法判断其他前向过程是否还有改进空间。

## 方法

把离散扩散的 ELBO 拆成两项：轨迹在何处跳转，以及在何时跳转（transition schedule $S$）。经典方法两项都要学；掩码扩散实际上把“何时跳”写进了反向过程，只学“跳到哪”。作者提出 schedule-conditioned diffusion（SCUD）：令 $q(S)=p(S)$，模型在每一步额外接收事件计数 $s_t$（每个位置已被破坏的次数），只预测上一状态。用参数 $\gamma$ 控制事件率；$\gamma\to1$ 表示几乎完全条件在 schedule 上，$\gamma\to0$ 退化为经典 SEDD。作者证明，均匀前向过程加 $\gamma=1-1/D$ 时，SCUD 的目标正好化为掩码扩散目标（命题 5.1），因此 masking 是 SCUD 的一个特例。

## 数据与规模

CIFAR-10，像素状态数 $B=128$ 与 $256$；UniRef50 蛋白序列，$B=31$；LM1B 语言，词表 30522。大图像模型训练 $2.6\times10^9$ 张图，语言模型训练 $1.1\times10^{10}$ tokens；蛋白实验另用 150M ESM2 预训练权重。未报告总 GPU 时数。

## 主结果

- CIFAR-10、$B=128$：均匀前向低于掩码扩散；SCUD 在 $\gamma=0.1$ 到 $1$ 之间插值两者，$\gamma$ 越大越接近掩码（图 1 右）。
- CIFAR-10、$B=256$：结构化前向加 SCUD 的 ELBO 优于掩码扩散与经典结构化扩散，作者称达到当时最优的图像 ELBO（图 4a，数值在图中）。
- UniRef50：SCUD + BLOSUM 困惑度 10.04，低于 DPLM 的 10.61、经典 BLOSUM 的 10.34、SCUD + 均匀的 10.95（表 2，150M ESM2 权重）。
- LM1B：SCUD + 掩码 37.82，SCUD + 10 近邻图 37.63；D3PM 的 76.9 用不同 tokenizer，作者注明不可直接比较（表 1）。
- 运行时间：SCUD 与经典离散扩散相差在 10% 以内（6.3 节）。

## 作者承认的局限

原文未单列 Limitations。Discussion 明确写：工作只比较 ELBO，没有研究采样质量；往 $S$ 里加入更多信息会让逆问题更难，式 2 第三项可能变大；语言上的 10 近邻结构只带来小幅改善，作者认为该前向过程还可改进。

## 可支撑的论点

- 掩码扩散的优势来自把已知的跳转时间分布写进反向过程，而非“吸收态”本身（第 3、5 节，命题 5.1）。
- 只要同样条件在跳转 schedule 上，带数据先验的结构化前向过程可以超过掩码扩散（图 4、表 2），说明前向过程仍有设计空间。
- 本文认为，这篇工作为 LLaDA 采用的掩码目标提供了理论定位，但它优化的是似然，不能直接推出 LLaDA 在生成质量或推理速度上的优势。

## 可引用图

- 图 1（`images/8cfaf512e4c14c6fe46d99b1deae7c1c9e8650338c18906a1e1245f018674a90.jpg`、`images/fce7aa08ea6e45c7aa9cfc360a637126f6e135b8a50a4931a9cc6bf643d8e968.jpg`）：左图对比“学何时与何处跳”和“只学何处跳”，右图给出 CIFAR-10 上随 $\gamma$ 的似然变化。
- 图 2（`images/ba446479eb469c67de8017c0654e2da32fdc1b680405aa7f1ce9320f86827e34.jpg`）：前向与反向转移率之差，掩码扩散的差接近零。
- 图 3（`images/66f00099b38d012e6793c4000d15cec15d8f3ff12926ac56907622de6da16b5f.jpg`）：SCUD 用每个位置的破坏次数 $s_t$ 取代单一时间 $t$。

## 关联

前史。它解释 LLaDA 所采用的掩码扩散为何有效，并把 masking 纳入更大的前向过程设计空间；不直接改进 LLaDA，但为“换前向过程是否值得”提供依据。
