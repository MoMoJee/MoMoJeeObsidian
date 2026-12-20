# LLaDA 大规模掩码扩散语言模型的算法创新与应用研究综述

## 摘要

大语言模型的能力通常通过自回归训练获得，其对固定生成顺序的依赖促使研究者探索其他概率建模方法。中国人民大学与蚂蚁集团提出的 LLaDA，以随机掩码训练和逐步去噪生成实现大规模语言建模。本文梳理其技术来源、算法机制、应用表现与局限。原论文中，LLaDA 8B Base 在 GSM8K 4-shot（四示例提示）评测中达到 70.3%，在古诗逆向补全中表现出较小的方向差异。这些结果支持掩码扩散的大规模建模可行性，实际效率与泛化表现仍受采样步数、训练数据及任务条件影响。

**关键词** LLaDA；掩码扩散；语言模型；双向注意力；并行解码

## 1 扩散语言建模的发展背景与研究团队

扩散建模通过前向扰动与反向恢复学习数据分布。Sohl-Dickstein 等人在 2015 年提出相关生成框架，DDPM 与随机微分方程方法随后发展了连续数据的去噪训练与采样理论 [1,2,3]。文本由离散词元构成，连续扩散需要处理词元表示与离散输出之间的转换。Diffusion-LM、DiffuSeq 和基于似然的连续扩散分别研究了可控生成、条件文本生成与概率建模 [4,5,6]。

离散扩散使扰动直接作用于词元。Austin 等人在 2021 年提出 D3PM，其中吸收态转移可将词元替换为掩码符号 [7]。连续时间框架与分布比值估计完善了相关建模方法 [8,9]，MDLM、MD4 和 RADD 则将掩码训练目标与生成分布联系起来 [10,11,12]。这些研究为大规模掩码语言生成提供了理论基础。

![D3PM 的离散转移核及前向、反向过程。引自文献 [@austin2021] 原文 Fig. 1。](../figures/from_papers/f03.png)

图 1：D3PM 的离散转移核及前向、反向过程。引自文献 [@austin2021] 原文 Fig. 1。

2025 年，中国人民大学高瓴人工智能学院与蚂蚁集团的 Nie、Zhu 等提出 LLaDA（Large Language Diffusion with mAsking）。模型以 80 亿参数、2.3 万亿词元从零预训练，随后进行监督微调，检验掩码扩散能否获得规模扩展、上下文学习和指令跟随能力 [13]。其研究重点由较小模型的概率估计进一步扩展到通用语言任务。

## 2 自回归生成的约束与 LLaDA 的创新定位

自回归模型按从左到右的顺序预测词元，其序列概率分解为

$$
p_\theta(x)=\prod_{i=1}^{L}p_\theta(x^i\mid x^{<i}) .
$$

其中，$L$ 为序列长度，$x^{<i}$ 表示当前位置之前的词元。这种分解便于训练和缓存，但常规生成具有顺序依赖，指定位置的预测条件也受到因果注意力约束。扩散方法允许根据任意已知位置预测缺失内容，因而具有处理双向条件和并行生成的潜力。相关理论研究同时指出，这些优势受数据依赖结构与采样条件制约 [14,15,16]。

LLaDA 的创新集中在掩码扩散的大规模训练与能力验证。它继承已有离散去噪目标，采用双向 Transformer，将预训练、指令微调和文本生成统一到条件词元预测中 [13]。DiffusionBERT 已研究扩散与掩码语言建模的结合 [17]，因此评价 LLaDA 时，需要明确其规模化贡献与已有机制之间的关系。

这一研究问题涉及生成分布和网络结构两个层次。Transformer 可以采用不同注意力约束，同一网络类型也能服务于不同概率目标。LLaDA 保留成熟的 Transformer 结构，改变训练时的条件组织与推理时的词元确定方式，从而检验语言能力对具体生成顺序的依赖。其理论依据、规模验证与任务比较需要分别评价。

## 3 随机掩码训练与反向文本生成机制

LLaDA 首先将完整序列 $x_0$ 转换为掩码序列 $x_t$。训练时采样 $t\sim U(0,1)$，每个位置独立地以概率 $t$ 替换为掩码符号 $\mathrm{M}$。网络同时访问全部可见位置，预测被掩码词元。训练目标为

$$
\mathcal{L}(\theta)=-\mathbb{E}_{t,x_0,x_t}\!\left[\frac{1}{t}\sum_{i=1}^{L}\mathbf{1}[x_t^i=\mathrm{M}]\log p_\theta(x_0^i\mid x_t)\right] .
$$

其中，$\mathbf{1}[\cdot]$ 限定损失只计算被掩码位置，$\theta$ 为网络参数。随机掩码率使模型接触不同程度的信息缺失，$1/t$ 加权使该目标对应生成分布负对数似然的上界 [10,11]。噪声日程与条件分布参数化进一步影响估计和采样方式 [18,12]。

当掩码率较低时，网络主要依据充分上下文恢复局部内容。掩码率较高时，可见信息减少，预测更依赖学习到的语言分布。不同掩码率的训练使模型学习相应条件分布，为从全掩码逐步生成提供训练基础。加权损失则将各噪声水平的预测任务联系到统一的概率目标。

![MDLM 的随机掩码率训练与 LM1B 困惑度比较。引自文献 [@sahoo2024] 原文 Fig. 1。](../figures/from_papers/f04.png)

图 2：MDLM 的随机掩码率训练与 LM1B 困惑度比较。引自文献 [@sahoo2024] 原文 Fig. 1。

![RADD 的条件分布预测与解析时间缩放结构。引自文献 [@ou2024] 原文 Fig. 1。](../figures/from_papers/f05.png)

图 3：RADD 的条件分布预测与解析时间缩放结构。引自文献 [@ou2024] 原文 Fig. 1。

监督微调保留输入提示，仅对回复词元加掩码，使模型学习给定提示的条件生成分布。LLaDA 使用 450 万对样本完成这一阶段。推理时，提示保持可见，回复区域从全掩码状态开始，每轮同时预测尚未确定的位置，再将其中低置信度的预测恢复为掩码。对于时间步 $t$ 到 $s<t$，重新掩码的比例约为 $s/t$，其余预测被保留 [13]。

![LLaDA 的预训练、监督微调与反向生成流程。引自文献 [@nie2025] 原文 Fig. 2。](../figures/from_papers/f01.png)

图 4：LLaDA 的预训练、监督微调与反向生成流程。引自文献 [@nie2025] 原文 Fig. 2。

采样步数与时间步安排共同决定每轮确定的词元数量，从而影响质量与速度。多个位置的预测结果还需满足联合依赖。LLaDA 的常用采样主要处理当前待确定位置，已确定词元的再次修订需要额外设计。分块扩散和半自回归方法进一步研究了局部去噪与顺序生成的结合 [19,20]。上述机制决定了后续评测应同时考察任务质量和解码条件。

## 4 大规模训练的实验证据与典型应用

规模实验首先检验掩码扩散能否随训练投入增加而改善。LLaDA 原论文在约 $10^{20}$ 至 $10^{23}$ FLOPs 范围内设置同数据自回归对照，六项任务的整体变化趋势具有可比性。公开模型比较则使用各模型已有权重，LLaDA 与 LLaMA3 的预训练量分别为 2.3T 和 15T 词元 [13]。这两类实验分别回答规模扩展与实际任务表现问题。

![LLaDA 与 LLaMA 系列基座及指令模型的基准表现。引自文献 [@nie2025] 原文 Fig. 1。](../figures/from_papers/f02.png)

图 5：LLaDA 与 LLaMA 系列基座及指令模型的基准表现。引自文献 [@nie2025] 原文 Fig. 1。

数学和代码任务体现了 LLaDA 的应用能力。原论文的基座评测中，GSM8K 4-shot 准确率为 70.3%，LLaMA3 8B 为 48.7%，HumanEval 零样本 pass@1分别为 35.4% 和 34.8%。LLaDA 在 BBH 上则为 49.7%，低于后者的 62.1%。由于训练数据不同，这些差异仅说明该协议下的表现。基座生成评测采用 1024 个位置和 1024 个采样步，也限制了从质量结果推断加速收益 [13]。

古诗补全更直接检验了生成方向的影响。对 496 对名句，LLaDA-8B-Instruct 的正向、逆向得分为 51.8% 和 45.6%，GPT-4o 对应为 82.7% 和 34.3%。LLaDA 的方向差异较小，逆向得分较高，但正向得分仍有差距。该实验显示 LLaDA 在所测古诗逆向补全任务中的表现优势，其结论范围限于所测古诗补全设置 [13]。

指令跟随构成第三类应用证据。监督微调后，原论文展示了翻译、受约束写作和多轮对话案例，说明掩码扩散能够在给定提示与历史上下文的条件下组织回复。案例展示主要回答功能能否实现，稳定的对话质量还需要覆盖更多输入和交互轮次的系统评测 [13]。

模型扩展围绕训练效率与条件输入展开。LLaDA-MoE 及其后续版本研究稀疏专家结构，iLLaDA 继续改进训练与生成 [21,22,23]。Dream 研究自回归权重适配，DSL-LLaDA 探索连续去噪适配，两者的初始化与训练方式均与原始 LLaDA 有别 [24,25]。

![LLaDA-MoE 的迭代生成与专家路由。引自文献 [@zhu2025moe] 原文 Fig. 2。](../figures/from_papers/f07.png)

图 6：LLaDA-MoE 的迭代生成与专家路由。引自文献 [@zhu2025moe] 原文 Fig. 2。

视觉扩展中，LLaDA-V 与 LaViDa 将视觉表示作为文本生成条件，MMaDA 进一步处理统一的多模态词元生成 [26,27,28]。医学图像理解、视觉词元剪枝和论证摘要分别检验了领域适配、输入压缩与定向修订 [29,30,31]。这些工作拓展了应用范围，也增加了对输入组织和解码控制的要求。

![LaViDa 的视觉编码与条件文本去噪结构。引自文献 [@li2025lavida] 原文 Fig. 2。](../figures/from_papers/f16.png)

图 7：LaViDa 的视觉编码与条件文本去噪结构。引自文献 [@li2025lavida] 原文 Fig. 2。

## 5 双向去噪的计算代价与适用条件

双向注意力使已知位置能够参与缺失词元预测，同时增加重复计算。原始 LLaDA 无法直接采用自回归模型的标准键值缓存（KV cache），且需要预设回复采样区域的长度。结束符之后的内容会被删除，因此预设长度与实际回复长度应予区分 [13]。Fast-dLLM 通过近似缓存和置信度控制减少计算，dLLM-Cache、Sparse-dLLM 与 Dynamic-dLLM 进一步研究缓存复用和计算调度 [32,33,34,35]。

![Fast-dLLM 在 GSM8K 5-shot（五示例提示）评测中的吞吐量与准确率比较。引自文献 [@wu2025fast] 原文 Fig. 1(a)。](../figures/from_papers/f08.png)

图 8：Fast-dLLM 在 GSM8K 5-shot（五示例提示）评测中的吞吐量与准确率比较。引自文献 [@wu2025fast] 原文 Fig. 1(a)。

加速结论需要绑定具体配置。Fast-dLLM 在单张 A100 80GB、GSM8K 5-shot、生成长度 256 的设置下，将吞吐量从 6.7 提高到 54.4 词元/秒，准确率从 79.3% 变为 78.5% [32]。该结果同时报告计算收益和质量变化，有助于判断近似缓存与并行解码的实际代价。

并行预测的限制在于同一步内词元间的依赖。依赖导向采样、延迟确定与辅助词元选择据此调整生成顺序 [36,37,38]，冗余计算压缩与掩码监督调整进一步改变计算分配 [39,40]。并行度评测和重掩码复核显示，扩大并行数量及增加修订操作的收益具有任务依赖性 [41,42,43]。训练目标差异也会影响少步生成质量 [44]。

后训练主要处理似然估计、奖励分配和修订能力。LLaDA 1.5 采用方差缩减偏好优化，d1 则研究扩散模型的强化学习推理训练 [45,46]。过程奖励、答案引导及风险约束方法调整训练信号 [47,48,49]，其他工作研究扩散推理链和伪似然训练 [50,51]。

![d1 的扩散生成、单步对数概率估计与提示随机掩码。引自文献 [@zhao2025d1] 原文 Fig. 2。](../figures/from_papers/f13.png)

图 9：d1 的扩散生成、单步对数概率估计与提示随机掩码。引自文献 [@zhao2025d1] 原文 Fig. 2。

修订方法还需要协调训练与推理。SCOPE 训练模型处理自生成错误，I-DLM 分析预测一致性 [52,53]。概念条件与重掩码控制改变恢复过程的信息利用和词元选择 [54,55]，奖励加权与知识编辑则分别干预采样分布和模型知识 [56,57]。推理搜索与渐进分块也可增加推理计算 [58,59,60]。这些方法使用不同模型、数据和预算，统一条件下的优劣仍需验证。

应用评价因此需要进一步考察上下文长度和多轮状态处理。LongLLaDA、LLaDA-UI 与 DIFFA 分别研究长上下文、图形界面操作和语音理解 [61,62,63]。智能体评测中的重复操作和工具调用错误表明，所测模型仍有多轮执行困难 [64]。置信度校准与逐层表示分析则提供了额外的可靠性和计算诊断 [65,66]，相关图件列于附录。

![具身任务中的重复操作与工具调用错误示例。引自文献 [@lu2026bitter] 原文 Fig. 2。](../figures/from_papers/f22.png)

图 10：具身任务中的重复操作与工具调用错误示例。引自文献 [@lu2026bitter] 原文 Fig. 2。

## 6 算法创新的研究意义与后续发展问题

LLaDA 将掩码扩散扩展到大规模从零训练，通过规模对照、语言任务和古诗补全验证了其建模能力。随机掩码目标与双向预测共同支持灵活的条件生成，实际效果仍取决于训练数据和采样设置。后续研究需要在统一任务与计算预算下，检验缓存、并行确定和词元修订能否持续改善质量与速度的关系，并进一步评估长上下文及多轮应用的可靠性。

## 附录 相关算法结构与应用评测图件

以下图件补充第 3 至第 5 节的机制和评测讨论，分别说明权重适配、缓存、修订、多模态条件与可靠性诊断。

![Dream 的自回归建模与全注意力扩散建模。引自文献 [@ye2025dream] 原文 Fig. 2。](../figures/from_papers/f06.png)

图 11：Dream 的自回归建模与全注意力扩散建模。引自文献 [@ye2025dream] 原文 Fig. 2。

该结构比较说明权重适配涉及注意力方式与预测位置的调整。

![Sparse-dLLM 的缓存延迟、驱逐与刷新流程。引自文献 [@song2026sparse] 原文 Fig. 3。](../figures/from_papers/f09.png)

图 12：Sparse-dLLM 的缓存延迟、驱逐与刷新流程。引自文献 [@song2026sparse] 原文 Fig. 3。

该流程通过选择缓存状态减少重复计算，同时保留刷新步骤。

![相邻去噪步的注意力、前馈网络与键值表示相似性。引自文献 [@liu2026cache] 原文 Fig. 1。](../figures/from_papers/f10.png)

图 13：相邻去噪步的注意力、前馈网络与键值表示相似性。引自文献 [@liu2026cache] 原文 Fig. 1。

不同模块与位置的变化程度不同，为近似复用提供了实证依据。

![掩码扩散与自回归模型的六类任务表现。引自文献 [@zhong2026parallel] 原文 Fig. 2。](../figures/from_papers/f11.png)

图 14：掩码扩散与自回归模型的六类任务表现。引自文献 [@zhong2026parallel] 原文 Fig. 2。

多任务结果用于检验性能差异是否超出单一数学基准。

![WINO 与 Fast-dLLM 在不同块长下的准确率及网络评估次数。引自文献 [@frkovic2026confidence] 原文 Fig. 1。](../figures/from_papers/f12.png)

图 15：WINO 与 Fast-dLLM 在不同块长下的准确率及网络评估次数。引自文献 [@frkovic2026confidence] 原文 Fig. 1。

不同块长下的结果说明，重掩码收益需要结合质量与计算次数评价。

![D3IM 的词元修订与 SCOPE 的自生成错误训练。引自文献 [@yu2026scope] 原文 Fig. 1。](../figures/from_papers/f14.png)

图 16：D3IM 的词元修订与 SCOPE 的自生成错误训练。引自文献 [@yu2026scope] 原文 Fig. 1。

已确定词元的再次修改需要相应的采样操作和训练支持。

![I-DLM 的跨解码步预测一致性。引自文献 [@yu2026introspective] 原文 Fig. 1。](../figures/from_papers/f15.png)

图 17：I-DLM 的跨解码步预测一致性。引自文献 [@yu2026introspective] 原文 Fig. 1。

相邻步骤的预测变化用于分析不确定位置及其稳定程度。

![MMaDA 的三阶段训练与多模态推理流程。引自文献 [@yang2025mmada] 原文 Fig. 2。](../figures/from_papers/f17.png)

图 18：MMaDA 的三阶段训练与多模态推理流程。引自文献 [@yang2025mmada] 原文 Fig. 2。

多模态统一生成需要同时考虑词元表示与阶段性训练目标。

![LLaDA-V 的视觉条件监督微调与反向生成。引自文献 [@you2025v] 原文 Fig. 2。](../figures/from_papers/f18.png)

图 19：LLaDA-V 的视觉条件监督微调与反向生成。引自文献 [@you2025v] 原文 Fig. 2。

视觉输入作为条件参与文本去噪，掩码训练针对回复部分。

![LLaDA-8B-Base 在不同上下文长度与目标深度下的检索得分。引自文献 [@liu2026long] 原文 Fig. 2。](../figures/from_papers/f19.png)

图 20：LLaDA-8B-Base 在不同上下文长度与目标深度下的检索得分。引自文献 [@liu2026long] 原文 Fig. 2。

该热图刻画基座模型的检索限制，横轴覆盖至 32000 词元。

![LLaDA-UI 的图形界面视觉输入与 LLaDA 2.0 解码结构。引自文献 [@gu2026ui] 原文 Fig. 2。](../figures/from_papers/f20.png)

图 21：LLaDA-UI 的图形界面视觉输入与 LLaDA 2.0 解码结构。引自文献 [@gu2026ui] 原文 Fig. 2。

该模型根据图形界面观测生成操作动作。

![DIFFA 的语音识别与语音问答两阶段适配训练。引自文献 [@zhou2026diffa] 原文 Fig. 2。](../figures/from_papers/f21.png)

图 22：DIFFA 的语音识别与语音问答两阶段适配训练。引自文献 [@zhou2026diffa] 原文 Fig. 2。

语音编码器与掩码预测网络保持冻结，语义及声学适配器参与训练。

![LLaDA-8B 与 Qwen2.5-7B 在 GSM8K 上的期望校准误差。引自文献 [@li2026paradox] 原文 Fig. 1(a)。](../figures/from_papers/f23.png)

图 23：LLaDA-8B 与 Qwen2.5-7B 在 GSM8K 上的期望校准误差。引自文献 [@li2026paradox] 原文 Fig. 1(a)。

校准误差量化了预测置信度与实际正确率之间的偏离。

![LLaDA-8B 与 Llama-3.1-8B 的逐层通道激活分布。引自文献 [@conzelmann2026collapse] 原文 Fig. 1。](../figures/from_papers/f24.png)

图 24：LLaDA-8B 与 Llama-3.1-8B 的逐层通道激活分布。引自文献 [@conzelmann2026collapse] 原文 Fig. 1。

逐层激活分布补充了任务分数之外的表示特征分析。

## 参考文献

[1] Sohl-Dickstein, Jascha; Weiss, Eric A.; Maheswaranathan, Niru; Ganguli, Surya. Deep Unsupervised Learning using Nonequilibrium Thermodynamics. Proceedings of the 32nd International Conference on Machine Learning, 2256--2265, 2015.
[2] Ho, Jonathan; Jain, Ajay; Abbeel, Pieter. Denoising Diffusion Probabilistic Models. Advances in Neural Information Processing Systems 33, 2020.
[3] Song, Yang; Sohl-Dickstein, Jascha; Kingma, Diederik P.; Kumar, Abhishek; Ermon, Stefano; Poole, Ben. Score-Based Generative Modeling through Stochastic Differential Equations. International Conference on Learning Representations, 2021.
[4] Xiang Li; John Thickstun; Ishaan Gulrajani; Percy Liang; Tatsunori Hashimoto. Diffusion-LM Improves Controllable Text Generation. Advances in Neural Information Processing Systems 35, 2022.
[5] Gong, Shansan; Li, Mukai; Feng, Jiangtao; Wu, Zhiyong; Kong, Lingpeng. DiffuSeq: Sequence to Sequence Text Generation with Diffusion Models. International Conference on Learning Representations, 2023.
[6] Ishaan Gulrajani; Tatsunori Hashimoto. Likelihood-Based Diffusion Language Models. arXiv preprint arXiv:2305.13301, 2023.
[7] Austin, Jacob; Johnson, Daniel D.; Ho, Jonathan; Tarlow, Daniel; Berg, Rianne van den. Structured Denoising Diffusion Models in Discrete State-Spaces. Advances in Neural Information Processing Systems 34, 2021.
[8] Andrew Campbell; Joe Benton; Valentin De Bortoli; Thomas Rainforth; George Deligiannidis; Arnaud Doucet. A Continuous Time Framework for Discrete Denoising Models. Advances in Neural Information Processing Systems 35, 2022.
[9] Lou, Aaron; Meng, Chenlin; Ermon, Stefano. Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution. Proceedings of the 41st International Conference on Machine Learning, 2024.
[10] Subham Sahoo; Marianne Arriola; Yair Schiff; Aaron Gokaslan; Edgar Marroquin; Justin Chiu; Alexander Rush; Volodymyr Kuleshov. Simple and Effective Masked Diffusion Language Models. Advances in Neural Information Processing Systems 37, 2024.
[11] Jiaxin Shi; Kehang Han; Zhe Wang; Arnaud Doucet; Michalis Titsias. Simplified and Generalized Masked Diffusion for Discrete Data. Advances in Neural Information Processing Systems 37, 2024.
[12] Ou, Jingyang; Nie, Shen; Xue, Kaiwen; Zhu, Fengqi; Sun, Jiacheng; Li, Zhenguo; Li, Chongxuan. Your Absorbing Discrete Diffusion Secretly Models the Conditional Distributions of Clean Data. International Conference on Learning Representations, 2025.
[13] Shen Nie; Fengqi Zhu; Zebin You; Xiaolu Zhang; Jingyang Ou; Jun Hu; Jun Zhou; Yankai Lin; others. Large Language Diffusion Models. Advances in Neural Information Processing Systems 38, 2025.
[14] Guhao Feng; Yihan Geng; Jian Guan; Wei Wu; Liwei Wang; Di He. Theoretical Benefit and Limitation of Diffusion Language Model. arXiv preprint arXiv:2502.09622, 2025.
[15] Ziqi Jin; Bin Wang; Xiang Lin; Lidong Bing; Aixin Sun. On the Role of Discreteness in Diffusion LLMs. arXiv preprint arXiv:2512.22630, 2025.
[16] Gen Li; Changxiao Cai. Breaking AR's Sampling Bottleneck: Provable Acceleration via Diffusion Language Models. arXiv preprint, 2025.
[17] Zhengfu He; Tianxiang Sun; Qiong Tang; Kuanning Wang; Xuanjing Huang; Xipeng Qiu. DiffusionBERT: Improving Generative Masked Language Models with Diffusion Models. Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, 4521--4534, 2023.
[18] Alan Amin; Nate Gruver; Andrew Wilson. Why Masking Diffusion Works: Condition on the Jump Schedule for Improved Discrete Diffusion. Advances in Neural Information Processing Systems 38, 2025.
[19] Arriola, Marianne; Gokaslan, Aaron; Chiu, Justin T.; Yang, Zhihan; Qi, Zhixuan; Han, Jiaqi; Sahoo, Subham Sekhar; Kuleshov, Volodymyr. Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models. International Conference on Learning Representations, 2025.
[20] Xiaochuang Han; Sachin Kumar; Yulia Tsvetkov. SSD-LM: Semi-autoregressive Simplex-based Diffusion Language Model for Text Generation and Modular Control. Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics, 11575--11596, 2023.
[21] Fengqi Zhu; Zebin You; Xing, Yipeng; Zenan Huang; Lin Liu; Yihong Zhuang; Guoshan Lu; Kangyu Wang; others. LLaDA-MoE: A Sparse MoE Diffusion Language Model. arXiv preprint arXiv:2509.24389, 2025.
[22] Fengqi Zhu; Shaoxuan Xu; Jingyang Ou; Zebin You; Yi Xing; Huabin Liu; Xiaolu Zhang; Jun Zhou; others. LLaDA MoE v2: Scaling Mixture-of-Experts Diffusion Language Models. arXiv preprint arXiv:2608.03457, 2026.
[23] Shen Nie; Qiyang Min; S Xu; Z Zhangqin Huang; Y Song; Yong Shan; Yankai Lin; Weidong Zhao; others. Improved Large Language Diffusion Models. arXiv preprint, 2026.
[24] Ye, Jiacheng; Xie, Zhihui; Zheng, Lin; Gao, Jiahui; Wu, Zirui; Jiang, Xin; Li, Zhenguo; Kong, Lingpeng. Dream 7B: Diffusion Large Language Models. arXiv preprint arXiv:2508.15487, 2025.
[25] Longxuan Yu; Yunshu Wu; Yu Fu; Siheng Xiong; Rob Brekelmans; Hui Liu; Yue Dong; Greg Ver Steeg. DSL-LLaDA: Scaling Continuous Denoising to 8B Masked Diffusion LMs. arXiv preprint arXiv:2606.01024, 2026.
[26] Zebin You; Shen Nie; Xiaolu Zhang; Jun Hu; Jun Zhou; Zhiwu Lu; Ji-Rong Wen; Chongxuan Li. LLaDA-V: Large Language Diffusion Models with Visual Instruction Tuning. arXiv preprint arXiv:2505.16933, 2025.
[27] Shufan Li; Konstantinos Kallidromitis; Hritik Bansal; Akash Gokul; Yusuke Kato; Kazuki Kozuka; Jason Kuen; Zhe Lin; others. LaViDa: A Large Diffusion Language Model for Multimodal Understanding. Advances in Neural Information Processing Systems 38, 2025.
[28] Ling Yang; Ye Tian; Bowen Li; Xinchen Zhang; Ke Shen; Yunhai Tong; Mengdi Wang. MMaDA: Multimodal Large Diffusion Language Models. Advances in Neural Information Processing Systems 38, 2025.
[29] Xuanzhao Dong; Wenhui Zhu; Xiwen Chen; Zhipeng Wang; Peijie Qiu; Shao Tang; Xin Shane Li; Yalin Wang. LLaDA-MedV: Exploring Large Language Diffusion Models for Biomedical Image Understanding. arXiv preprint arXiv:2508.01617, 2025.
[30] Zhewen Wan; Tianchen Song; Chen Lin; Zhiyong Zhao; Xianpeng Lang. Efficient Token Pruning for LLaDA-V. arXiv preprint arXiv:2601.20168, 2026.
[31] Hao Li; Yizheng Sun; Viktor Schlegel; Kailai Yang; Riza Batista-Navarro; Goran Nenadić. Arg-LLaDA: Argument Summarization via Large Language Diffusion Models and Sufficiency-Aware Refinement. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics, 7408--7421, 2026.
[32] Chengyue Wu; Hao Zhang; Shuchen Xue; Zhijian Liu; Shizhe Diao; Ligeng Zhu; Ping Luo; Song Han; others. Fast-dLLM: Training-free Acceleration of Diffusion LLM by Enabling KV Cache and Parallel Decoding. arXiv preprint arXiv:2505.22618, 2025.
[33] Liu, Zhiyuan; Yang, Yicun; Zhang, Yaojie; Chen, Junjie; Zou, Chang; Wei, Qingyan; Wang, Shaobo; Zhu, Yichen; others. dLLM-Cache: Accelerating Diffusion Large Language Models with Adaptive Caching. arXiv preprint arXiv:2506.06295, 2025.
[34] Yuerong Song; Xiaoran Liu; Ruixiao Li; Zhigeng Liu; Zengfeng Huang; Qipeng Guo; Ziwei He; Xipeng Qiu. Sparse-dLLM: Accelerating Diffusion LLMs with Dynamic Cache Eviction. arXiv preprint, 2026.
[35] Tianyi Wu; Xiaoxi Sun; Yanhua Jiao; Yulin Li; Yixin Chen; Yunhao Cao; Yiqi Hu; Zhuotao Tian. Dynamic-dLLM: Dynamic Cache-Budget and Adaptive Parallel Decoding for Training-Free Acceleration of Diffusion LLM. International Conference on Learning Representations, 2026.
[36] Xueyu Zhou; Yangrong Hu; Jian Huang. DOS: Dependency-Oriented Sampler for Masked Diffusion Language Models. Findings of the Association for Computational Linguistics: ACL 2026, 17404--17419, 2026.
[37] Yingte Shu; Yuchuan Tian; Chao Xu; Yunhe Wang; Hanting Chen. Deferred Commitment Decoding for Diffusion Language Models. arXiv preprint arXiv:2601.02076, 2026.
[38] Giries Abu Ayoub; Mario Alessandro Barbara; Lluís Pastor-Pérez; Tanja Bien; Aneesh Barthakur; Alaa Maalouf; Loay Mualem. Supportive Token Revealing for Fast Diffusion Language Model Decoding. arXiv preprint arXiv:2606.04236, 2026.
[39] Zhenbang Du; Kejing Xia; Xinrui Zhong; Yonggan Fu; Nicolai Oswald; Binfei Ji; Brucek Khailany; Pavlo Molchanov; Yingyan Lin. dLLM : Accelerating Diffusion Large Language Models via Spatio-Temporal Redundancy Reduction. arXiv preprint arXiv:2604.18995, 2026.
[40] Lingjie Chen; Ruizhong Qiu; Yuyu Fan; Yanjun Zhao; Hanghang Tong. TRIMS: Trajectory-Ranked Instruction Masked Supervision for Diffusion Language Models. arXiv preprint, 2026.
[41] Yangyang Zhong; Yanmei Gu; Zhengqing Zang; Xiaomeng Li; Yuqi Ding; Xibei Jia; Yuting Shen; Zhenzhong Lan; others. Parallelism and Generation Order in Masked Diffusion Language Models: Limits Today, Potential Tomorrow. Findings of the Association for Computational Linguistics: ACL 2026, 7178--7218, 2026.
[42] Jiahao Kuang; Yangfan Gao; Tao Gui; Yuanbin Wu; Qi Zhang; Xuanjing Huang; Tao Ji. A Few More Tokens Ahead: Reinforcing Parallelism in Diffusion LLMs. arXiv preprint arXiv:2610.18200, 2026.
[43] Stipe Frkovic; Metod Jazbec; Dan Zhang; Christian A. Naesseth; Ilija Bogunovic; Eric Nalisnick. Re-evaluating Confidence Remasking in Masked Diffusion Language Models. arXiv preprint arXiv:2606.12232, 2026.
[44] Nikita Gushchin; Dmitry Baranchuk; Alexander Andreevich Korotin. Alpha Diffusion Language Models: Factorization Alone Is Not the Problem. arXiv preprint, 2026.
[45] Fengqi Zhu; Rongzhen Wang; Shen Nie; Xiaolu Zhang; Chunwei Wu; Jun Zhou; Yankai Lin; Jianfei Chen; others. LLaDA 1.5: Variance-Reduced Preference Optimization for Large Language Diffusion Models. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics, 11425--11460, 2026.
[46] Siyan Zhao; Devaansh Gupta; Qinqing Zheng; Aditya Grover. d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning. arXiv preprint arXiv:2504.12216, 2025.
[47] Shaoan Xie; Lingjing Kong; Xiangchen Song; Xinshuai Dong; Guangyi Chen; Eric P. Xing; Kun Zhang. Advancing Reasoning in Diffusion Language Models with Denoising Process Rewards. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 42703--42720, 2026.
[48] Juhyeong Kim; Gyunyeop Kim; Sangwoo Kang. AG-GRPO: Answer-Guided GRPO for Masked Diffusion Language Models. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics, 37175--37191, 2026.
[49] Ruikang Zhao; Zhenting Wang; He Gao; Ligong Han. SLIM-RL: Risk-Budgeted Random-Masking RL for Diffusion LLMs Without Trajectory Slicing. arXiv preprint arXiv:2607.00208, 2026.
[50] Zemin Huang; Zhiyang Chen; Zijun Wang; Tiancheng Li; Guo-Jun Qi. Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models. Advances in Neural Information Processing Systems 38, 2025.
[51] Shiv Shankar. Pseudo-Likelihood Training for Reasoning Diffusion Language Models. arXiv preprint, 2026.
[52] Longxuan Yu; Shaorong Zhang; Yu Fu; Hui Liu; Yue Dong; Greg Ver Steeg. Revise, Don't Freeze: Sampler-Matched Training for Self-Correcting Masked Diffusion Language Models. arXiv preprint, 2026.
[53] Yifan Yu; Yuqing Jian; Junxiong Wang; Zhongzhu Zhou; Donglin Zhuang; Xinyu Fang; Sri Yanamandra; Xiaoxia Wu; others. Introspective Diffusion Language Models. arXiv preprint arXiv:2604.11035, 2026.
[54] Kairong Han; Nuanqiao Shan; Ziyu Zhao; Zijing Hu; Xinpeng Dong; Junjian Ye; Lujia Pan; Fei Qing Wu; others. C2DLM: Causal Concept-Guided Diffusion Large Language Models. arXiv preprint, 2026.
[55] Masaki Asada; Makoto Miwa. Principled Self-Correction in Discrete Diffusion: A UCB-Guided Framework for Text Generation. arXiv preprint, 2026.
[56] Daehoon Gwak; Minseo Jung; Junwoo Park; Minho Park; ChaeHun Park; Junha Hyung; Jaegul Choo. Reward-Weighted Sampling: Enhancing Non-Autoregressive Characteristics in Masked Diffusion LLMs. arXiv preprint, 2025.
[57] Zhengtao Yao; Liuyang Song; Hongbo Zhang; Chenhao Wei; Haoyan Xu; Guang Yang; Siheng Wang. TimeROME-DLM: Temporal Causal Tracing and Low-Rank Inference-Time Knowledge Editing for Masked Diffusion Language Models. arXiv preprint, 2026.
[58] Zheng Huang; Kiran Ramnath; Yueyan Chen; Aosong Feng; Sangmin Woo; Balasubramaniam Srinivasan; Zhichao Xu; Kang Zhou; Shuai Wang; Haibo Ding; Lin Lee Cheong. Diffusion Language Model Inference with Monte Carlo Tree Search. Findings of the Association for Computational Linguistics: EACL 2026, 3493--3512, 2026.
[59] Jinbin Bai; Yixuan Li; Yuchen Zhu; Yi Xin; Qingyu Shi; Aosong Feng; Xiaohong Liu; Molei Tao; others. Prism: Efficient Test-Time Scaling via Hierarchical Search and Self-Verification for Discrete Diffusion Language Models. arXiv preprint, 2026.
[60] Hanchen Xia; Baoyou Chen; Yutang Ge; Guojiang Zhao; Siyu Zhu. T*: Progressive Block Scaling for Masked Diffusion Language Models Through Trajectory Aware Reinforcement Learning. arXiv preprint, 2026.
[61] Xiaoran Liu; Yuerong Song; Zhigeng Liu; Zengfeng Huang; Qipeng Guo; Ziwei He; Xipeng Qiu. LongLLaDA: Unlocking Long Context Capabilities in Diffusion LLMs. Proceedings of the AAAI Conference on Artificial Intelligence, 2026.
[62] Zhangxuan Gu; Haoxing Chen; Qi Qin; Yi Xin; Gan, Kai; Lin Liu; Long Cui; Xiaomei Wang; others. LLaDA-UI: Bringing Block-wise Diffusion to Vision-Language GUI Agents. arXiv preprint arXiv:2609.13287, 2026.
[63] Jiaming Zhou; Hongjie Chen; Shiwan Zhao; Jian Kang; Jie Li; Enzhi Wang; Yujie Guo; Haoqin Sun; others. DIFFA: Large Language Diffusion Models Can Listen and Understand. Proceedings of the AAAI Conference on Artificial Intelligence, 2026.
[64] Qingyu Lu; Liang Ding; Kanjian Zhang; Jinxia Zhang; Dacheng Tao. The Bitter Lesson of Diffusion Language Models for Agentic Workflows: A Comprehensive Reality Check. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics, 43997--44020, 2026.
[65] Yansi Li; Gongshen Liu; Zhuosheng Zhang. The Confidence Paradox: Unveiling the Latent Discriminative Power of Diffusion Large Language Models in Mathematical Reasoning. Findings of the Association for Computational Linguistics: ACL 2026, 43179--43196, 2026.
[66] Alexander Conzelmann; Albert Catalan-Tatjer; Shiwei Liu. Layer Collapse in Diffusion Language Models. arXiv preprint arXiv:2605.06366, 2026.
