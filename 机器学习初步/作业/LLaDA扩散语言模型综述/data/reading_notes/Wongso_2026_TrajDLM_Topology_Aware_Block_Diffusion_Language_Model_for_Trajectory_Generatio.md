# Wongso et al. 2026 — TrajDLM: Topology-Aware Block Diffusion Language Model for Trajectory Generation

- 目录：`data/mineru/Wongso_2026_TrajDLM_Topology_Aware_Block_Diffusion_Language_Model_for_Trajectory_Generatio`
- 发表处：arXiv 2605.10020（预印本）
- 机构：新南威尔士大学、香港科技大学（广州）
- 类型：应用

## 问题

合成 GPS 轨迹要同时满足两端：连续空间生成模型快，但不显式建模路网，容易生成不在路上的点；拓扑感知模型把轨迹表示为路段序列，却依赖搜索式自回归解码，生成速度受限。作者要在不牺牲路网合法性的前提下，用并行去噪换取吞吐。

## 方法

把轨迹写成离散路段序列，用 Block Discrete Denoising Diffusion（BD3-LM）：块间自回归、块内离散扩散，训练目标为块条件 NELBO。用 Road Network Encoder（GATv2）编码路段的 ID、长度、道路类型、经纬度，以及有向邻接与转向角，经 MLP 投影后替换语言模型的 token 嵌入。采样加拓扑约束：对不邻接的下一路段施加 $-\infty$ 惩罚，块内从左到右用 Gumbel-max 采样，按置信度提交 top-$k_t$，最后在首次到达 destination 处截断。另用 classifier-free guidance，$w=0.5$。

## 数据与规模

骨干为 Qwen3-0.6B 的 BD3-LM 版本；北京块长 32，波尔图与旧金山块长 64，采样 8 步。数据为 HOSER 预处理后的北京、波尔图、旧金山轨迹，路网最多约 4 万条路段；零样本迁移到 GeoLife（北京，2007–2011，多交通方式）。未报告训练算力。

## 主结果

- 三个城市共 15 项指标，8 项最优、5 项第二（表 1）。
- 北京 DTW 3.98，低于 HOSER 的 5.98；波尔图 6.71，旧金山 7.80（表 1，8 步，测试集全量）。
- 北京全局指标不如 HOSER（Distance 0.0289 对 0.0002），作者归因于小城市路网结构更固定（表 1、5.2 节）。
- GeoLife 零样本：Hausdorff 0.3733 对 HOSER 0.4894，DTW 3.2991 对 7.7533，但 Distance 0.0724 差于 0.0320（表 2）。
- 效率：5000 条测试轨迹、batch 16、8 步下，比 HOSER 最多快 2.8 倍，且 Hausdorff 更低（图 2）。
- 去掉 zone 级编码后北京 DTW 5.2626→3.9766、Hausdorff 0.4542→0.3640（表 3）。

## 作者承认的局限

原文 Limitations 列四条：需要 map-matching，训练与推理都依赖上游匹配质量；只在不超过 4 万条路段的路网上验证，悉尼 20 万条会超出 Qwen3-0.6B 的 15 万词表；只用一个骨干与一种扩散变体；没有显式时间建模，无法保证轨迹的时间真实性。

## 可支撑的论点

- 块扩散把块内并行与块间顺序结合，适合既有局部硬约束、又有长程依赖的序列生成（表 1、图 2）。
- 拓扑合法性可以放在采样层保证，不必改训练目标；邻接惩罚与目的截断把无效转移的概率压到零（4.3 节）。
- 本文认为，TrajDLM 的收益不只来自路网编码器：去掉 RNE 后仍优于使用 RNE 的 TS-TrajGen（5.3 节）。

## 可引用图

- 图 1（`images/3af7edc511a728e3181be1476e72c77bb164d510f98c4236a0a3612ea03df65f.jpg`）：BD3-LM、路网编码器与拓扑约束采样的整体结构。
- 图 2（`images/e174e7a83654514a7bdf80618fdcb0aeaedb946baa790ef2bb48aecfc7cadbf7.jpg`）：Hausdorff 距离与单条轨迹生成时间，三个城市上对比 HOSER、AR、MDLM。
- 图 3（`images/734879bea040dd71d6d753ae1ea874b1d75ae59d209efad041aa0ca00d2b89df.jpg`、`images/46ef2946ef29c40248896de6811adf9457278728f0da8ce8efaa995ffe64f313.jpg`）：DiffTraj 与 TrajDLM 的轨迹热图对比，后者更贴近真实路网分布。

## 关联

应用。它把块扩散语言模型用于轨迹生成，属于 LLaDA/BD3-LM 范式的跨域应用，不直接改动 LLaDA；其中“硬约束放进采样”的做法可迁移到其他结构化序列任务。
