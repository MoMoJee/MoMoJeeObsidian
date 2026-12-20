# Nosaka & Matsuzaki — Timestep Embeddings Trigger Collapse in Diffusion Text Generation

- 目录：`data/mineru/Timestep_Embeddings_Trigger_Collapse_in_Diffusion_Text_Generation`
- 发表处：未报告（预印本）
- 机构：东京理科大学
- 类型：方法（机理分析与正则）

## 问题

连续扩散文本生成存在“崩溃”：反向过程走到某个时间步之后，模型把已成形的文本改坏，而不是继续改进。已有解释集中在词嵌入与 rounding，办法是 MBR 重排或启发式修改。时间步嵌入的作用没有被单独检查。

## 方法

先提出正交因子化嵌入 OFE：词嵌入写成 $\mathbf{w}_k=R_\phi\overline{\mathbf{w}}_k$，$\overline{\mathbf{w}}_k$ 低维，$R_\phi$ 列正交。扩散状态与 Transformer 因此同维，可去掉上下投影 MLP，时间步嵌入与词嵌入在同一空间直接相加。再定义 Temporal Ambiguity Score：同一词在 $t$ 与 $t'$ 的 rounding 分布之间的 KL 期望，度量时间步嵌入把某词的噪声状态推近了哪些无关词。据此提出 STDL：把 $t'$ 固定为 0，约束各时间步的 $\mathbf{u}_\phi(\sqrt{\bar\alpha_t}\mathbf{w}_{y_i},t)$ 仍能 round 回原词；$t=0$ 时退化为普通 rounding 损失。

## 数据与规模

Quora Question Pairs 复述与 Wiki-Auto 简化，划分沿用 DiffuSeq；$T=2000$，sqrt 噪声表；Transformer 6 层、隐维 768，OFE 的 $d'=128$；Base 500K 步，OFE 200K 步，OFE+STDL 500K 步。参数量与算力未报告。

## 主结果

- 表 2(a) Quora：OFE 的 BLEU 19.21、BERTScore 74.86，低于 Base 的 22.19、77.39；OFE+STDL 为 27.24、83.60，接近 Difformer 的 28.52、83.80。
- 表 2(a)：OFE+STDL 不加 MBR 的 BLEU 27.24，高于 OFE 加 MBR(10) 的 25.85，且无额外生成时间。
- 表 2：Self-BLEU 从 OFE 的 30.67 升到 OFE+STDL 的 78.76，作者据此认为先前报告的扩散多样性可能部分来自损坏样本。
- 图 6：OFE 在反向过程后段三项指标持续下滑，OFE+STDL 基本持平；图 7：OFE 训练越久，小时间步的 TAS 越高。

## 作者承认的局限

只列一条：尚不清楚 STDL 是仅抑制崩溃，还是也压低了有益的生成多样性，需进一步研究。

## 可支撑的论点

- 连续扩散文本的崩溃可由时间步嵌入解释：它随训练把不同噪声水平下的词表示推向彼此，TAS 随训练上升（图 7）。
- 不改采样流程，只对词嵌入与时间步嵌入加一项一致性正则，即可显著缓解崩溃（表 2、图 6）。

## 可引用图

- 图 1（`images/13c0fecd660630c00840ad43ebe6d418aaf547de58dec0d67d426720d70b61b8.jpg`）：MLP 投影与 OFE 的结构差异。
- 图 5（`images/a6dc1800c419cf0f424e9537bea6d0f1b4e590a457f8283e1389849c2c3d46d4.jpg`）：时间步嵌入如何让不同词的噪声状态互相混淆。
- 图 6（`images/ad80d8d21bcfeefa38dcf4e904b8eb67ed8ee44cf13ff538f0e93d45f5dd6288.jpg`）：逐时间步的生成质量曲线。

## 关联

前史。讨论连续扩散文本（DiffuSeq、Difformer 一线）的训练机理，不涉及掩码扩散；但它对“去噪是否单调变好”的追问，与 LLaDA 的采样稳定性同源。