# Ye et al. 2024 — Diffusion of Thought: Chain-of-Thought Reasoning in Diffusion Language Models

- 目录：`data/mineru/Diffusion_of_Thought_Chain_of_Thought_Reasoning_in_Diffusion_Language_Models`
- 发表处：ICML 2024（arXiv 2402.07754）
- 机构：香港大学、华为诺亚方舟实验室、腾讯 AI Lab
- 类型：方法（推理）

## 问题

思维链逐 token 生成，中间步骤出错会向后累积，模型很难回头修改。扩散模型具备并行更新与迭代修正的潜力，但此前没人验证它能否承担思维链式推理。

## 方法

沿用 DiffuSeq 的部分加噪：问题 $s$ 固定为条件，只对理由 $r_1,\dots,r_n$ 加噪，让整条推理链沿扩散时间轴并行“扩散”出来。多遍变体 DoT$^{\mathrm{MP}}$ 逐条生成理由，把已生成理由接到条件后。为增强自纠，训练时加入 scheduled sampling（按衰减概率用模型自己预测的 $\hat{\mathbf{z}}_0$ 重新加噪）与 coupled sampling（对前序理由也加噪）；推理可叠加自洽解码，采样 20 条路径后多数投票。

## 数据与规模

从零训练 12 层 Transformer，规模接近 GPT2-small（124M）；微调底座为 Plaid（1.3B）、SEDD-small（170M）、SEDD-medium（424M）。任务为 4×4 与 5×5 乘法、布尔逻辑、GSM8K-Aug；用 8 张 V100-32G；默认采样 64 步，乘法用 1 步、布尔逻辑用 2 步。

## 主结果

- 表 1：三类简单任务上所有 DoT 变体均达 100%；4×4 从零训练的吞吐 62.5 it/s，GPT2-small 思维链 2.3 it/s，正文称最高约 27 倍加速。
- 表 1 GSM8K-Aug：SEDD-medium 53.5（自洽 59.4）、SEDD-small 45.3（51.8）、Plaid 32.6（36.3）；GPT2-medium 思维链 43.9、GPT2-large 44.8；从零训练仅 4.6。
- 表 2 消融：Plaid DoT 32.6，去 scheduled sampling 31.2；DoT$^{\mathrm{MP}}$ 37.7，去 coupled sampling 35.5；继续预训练加梯度引导仅 0.5。
- 图 3：8 个生成步下仍保持可用性能。

## 作者承认的局限

需要额外训练才能准确推理；预训练扩散模型仍处早期，规模远小于自回归大模型，无法直接与数百倍大的模型竞争。

## 可支撑的论点

- 推理收益主要来自把计算分配到去噪步数：简单任务 1 到 2 步即可，GSM8K 上分配 32 步后超过同规模自回归思维链（图 4a）。
- 本文认为，100% 乘法准确率说明扩散模型能建模精确符号运算，但它依赖针对任务的微调与推理链数据，不能直接外推为通用推理能力（表 1、第 6 节）。

## 可引用图

- 图 1（`images/4c61cab701b9eb859fec48a497874497d7a9a63b55b3f4e399080358b98582cc.jpg`、`images/506555626dd73ff95897ea86c19baa75ac53c626c9647da38ac237d7e98f1463.jpg`、`images/0c76e1a231bfb252d4547525007c13b1653308508d1bdcd86e0988a96dee379c.jpg`）：答案直出、思维链、隐式思维链与 DoT 四种范式。
- 图 2（`images/f220e56c12e5b3f0bc7625f06074f96a4d51ead8c71a99996c72e4a937c108c5.jpg`）：DoT 与多遍 DoT 的生成流程。
- 图 4a（`images/43b0de987784988c9b5ff61c404c00750a3ba07c6f5892ddaf898044630f87ed.jpg`）：准确率随推理步数的变化。

## 关联

同期。它与 LLaDA 同期追问扩散模型能否推理，底座是 Plaid 与 SEDD；对主线属于扩展式应用。它提供的 SFT 加自洽基线，后来成为 d1 等强化学习工作的对照。
