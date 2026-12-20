# Chen et al. 2025 — LLM-DR: A Novel LLM-Aided Diffusion Model for Rule Generation on Temporal Knowledge Graphs

- 目录：`data/mineru/LLM_DR_A_Novel_LLM_Aided_Diffusion_Model_for_Rule_Generation_on_Temporal_Knowledge_Graphs`
- 发表处：未标注（正文按 AAAI 模板排版）
- 机构：国防科技大学计算机学院、湖南人文科技学院信息学院
- 类型：应用（时序知识图谱外推中的规则生成）

## 问题

规则式时序知识图谱外推可解释，但规则搜索空间随长度指数增长。用 LLM 扩充规则会受 prompt 措辞与幻觉影响；纯统计置信度在稀疏或有噪声的图上会漏掉“支持不足但逻辑合理”的规则，也会保留高频伪规则。

## 方法

先用 TLogic 式随机游走采样时序路径，按时间先后约束（式 2）对齐成一阶 Horn 规则（式 1）。规则体的 RNN 编码作为 $x_0$、规则头作为条件，在连续潜空间做高斯扩散，用 classifier-free guidance（式 8）控制生成；反向由 MLP 预测 $x_0$，损失为加权去噪 MSE（式 10、11）。GPT-3.5-turbo 在生成前按语义相似度选 $k$ 个候选关系作约束并多轮投票；生成后用 CoT 粗筛，再用 BERT 余弦相似度算细粒度分数（式 12、13）。

## 数据与规模

四个基准：ICEWS14、ICEWS18、ICEWS05-15、GDELT；评价为时间过滤下的链接预测，指标 MRR、Hits@1/3/10，五次运行取均值并省略方差。扩散模型规模与训练算力未报告；LLM 统一用 GPT-3.5-turbo。

## 主结果

- 表 1：ICEWS14 MRR 50.5、H@1 40.6、H@10 67.0，最强基线 HiSMatch 为 46.4/35.9/66.8；ICEWS18 为 38.2/30.4/55.6；ICEWS05-15 为 58.9/50.5/75.3；GDELT 为 30.7/22.5/42.6。
- 表 2，ICEWS14：去扩散 43.8，LLM 替代扩散 46.6，去生成约束 49.4，去粗筛 48.8，细粒度换 LLM 46.2。
- 图 2：ICEWS14 随机删改 25%–75% 训练事实，最极端条件下 MRR 仍高于 47。
- 表 4：ICEWS05-15→ICEWS14 迁移 MRR 32.9 对 TLogic 27.4；ICEWS18→ICEWS14 为 31.8 对 26.3。
- 表 3：生成规则与抽取规则的细粒度分数接近（0.726 对 0.724），粗筛仍把两条高分规则判为不可信，说明两级评价互补。

## 作者承认的局限

未单列。正文自述规则类方法在 Hits@10 上普遍弱于嵌入方法，只能缓解、不能消除。

## 可支撑的论点

- 扩散可作为离散符号结构（规则体）的生成先验，LLM 负责语义约束与筛选：去掉扩散、改用 LLM 生成，MRR 分别下降 6.7 与 3.9（表 2）。
- 本文认为，这里的扩散是连续潜空间高斯扩散，与 LLaDA 的离散掩码只是同名方法族，不能当作掩码扩散语言模型的证据。

## 可引用图

- 图 1（`images/606fd8bae3a8e3216716ac219cf525a1b6c4e1a357555533cf3ed8952fb804c7.jpg`）：规则抽取、扩散生成、粗到细评价三段流程，说明 LLM 与扩散的分工。
- 图 2（`images/d2ba9fd6a64242138e74dfc472bf639a761f2111dd97f72f93bf3adaedd722d4.jpg`、`images/aa456957f4ae46b33c8b03f0e09efdade28ccdcda54d69e2c86618412e79a347.jpg`）：稀疏与噪声扰动下的 MRR 曲线。

## 关联

应用/旁支。扩散只用于规则体生成，与 LLaDA 无方法继承，在综述中只能作为“扩散用于离散结构”的边界案例。
