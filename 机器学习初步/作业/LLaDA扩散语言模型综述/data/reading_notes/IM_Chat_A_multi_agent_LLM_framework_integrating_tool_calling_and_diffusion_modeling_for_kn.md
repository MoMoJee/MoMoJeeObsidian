# Lee et al.（年份未标注） — IM-Chat: A Multi-agent LLM Framework Integrating Tool-Calling and Diffusion Modeling for Knowledge Transfer in Injection Molding Industry

- 目录：`data/mineru/IM_Chat_A_multi_agent_LLM_framework_integrating_tool_calling_and_diffusion_modeling_for_kn`
- 发表处：预印本（文中未标注会议或期刊）
- 机构：韩国科学技术院（KAIST）机械工程系、产业技术研究院（IAE）
- 类型：应用 / 系统

## 问题

注塑行业老师傅退休、多语言工人增多，经验知识难以传承；文档型知识（故障表、手册）与产线数值知识（工艺参数）彼此分离。现有单模型 LLM 容易幻觉，也缺少把生成式模型当作工具调用的多智能体流程。

## 方法

基于 LangChain/LangGraph 的多智能体系统。Task Formatter 整理多轮输入并译成英文；Classifier 分流；注塑任务走 Planner→Executor→Supervisor→Replanner 的 plan-and-execute 循环，通用任务走 ReAct 加搜索。四个工具：联网搜索、故障表 RAG（CSV 分块，cosine top-2）、227 页手册 RAG（GPT-4o 解析 PDF，top-20 后用 MMR 选 7 页），以及在 2,794 条产线数据上训练的 CFGDM。CFGDM 输入 4 个环境变量与良/次品标签，输出 10 个工艺参数；生成 64 组候选，用 CatBoost 代理模型按良品概率排序取第一。

## 数据与规模

CFGDM 为 1D U-Net（64 维、4 头、$T=1000$、cosine schedule），训练 100k 步约 2,380 epoch，batch 64，学习率 $10^{-4}$，RTX 3090；数据为 2,571 条良品与 223 条次品。评测含 100 个单工具任务与 60 个混合任务，模型为 GPT-4o、GPT-4o-mini、GPT-3.5-turbo，采用 10 分制人工评分与 LLM judge。LLM 参数量未报告。

## 主结果

- 单工具任务总分：IM-Chat（GPT-4o）8.65 vs 微调单智能体 5.50；延迟 24.4 s vs 1.34 s；成本 $0.0190 vs $0.0010（表 1）。
- 混合任务总分：7.19 vs 2.50；延迟 66.0 s vs 1.52 s；成本 $0.0427 vs $0.0060（表 1）。
- 扩散模型子任务：10.00 vs 2.00，是差距最大的一项（表 1）。
- GPT-4o 的“扩散+故障表”混合任务 9.2 分，“扩散+手册”7.0，“扩散+搜索”5.4（图 6b）。
- 人工评分与 LLM judge 的 Pearson 相关仅 -0.14、0.25、0.35（第 3.1 节）。
- CFGDM 虚拟验证：64,000 组良品中误生成 1.248%，64,000 组次品中 2.013%；真实产线 15 件中 13 件良品（第 2.3.1 节）。

## 作者承认的局限

Discussion/Conclusion 明确写到：图像、表格、工程图等视觉内容解析能力有限，纯文本也有非标准格式与特殊符号；工具集有限，缺仿真器、优化器、CAD 等；依赖商业 LLM API，延迟与成本高，并有数据隐私和 vendor lock-in 风险；对模糊或不完整输入敏感，格式化后仍可能答不好。

## 可支撑的论点

- 把扩散模型当作可调用工具、而不是让 LLM 直接回归数值，能把数值子任务从 2.00 提到 10.00（表 1），支持“生成模型+工具调用”在工业决策中的必要性。
- 多智能体在混合任务上的准确率优势，以约 18–43 倍延迟和 7–19 倍成本换来（表 1），部署时应按任务复杂度分流。
- 本文认为，这里的扩散模型是连续 CFGDM，不是 LLaDA 或掩码扩散，因此只能作为“扩散模型落地边界”的旁证，不能用来评价 LLaDA 的文本能力（第 2.3 节）。

## 可引用图

- 图 1（`images/ada48979c01c3490a68a64ac66db3073eebe15d5721bf3a4092d0168aa28b96e.jpg`）：IM-Chat 总览，文档知识与扩散代理模型都作为工具接入。
- 图 4（`images/0bc85d0cc7c6f20371d1fab3f95d984485e608298f04e76a99843f6c423ac908.jpg`）：plan-execute-replan、RAG 检索、扩散参数生成三条执行流。

## 关联

应用（旁支）。它把连续扩散模型嵌入工业多智能体，展示扩散生成在文本之外的落地方式，与 LLaDA 主线是并行应用而非直接扩展。
