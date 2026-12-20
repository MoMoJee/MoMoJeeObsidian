# Bach et al. 2026 — Why Jailbreaks Succeed in Diffusion Language Models: An Energy Landscape Analysis

- 目录：`data/mineru/Bach_2026_Why_Jailbreaks_Succeed_in_Diffusion_Language_Models_An_Energy_Landscape_Analysis`
- 发表处：未标注（预印本）
- 机构：迪肯大学 A2I2、宾夕法尼亚州立大学
- 类型：评测（安全分析）

## 问题

dLLM 的越狱攻击与防御各针对单一漏洞：模板攻击修改初始状态，anchoring 在中途替换 token，DiffuGuard-SD 只看表示偏移。已有工作缺少一个解释“攻击为什么成功、彼此如何关联”的统一框架。

## 方法

作者把安全对齐看成塑造去噪能量景观：安全与有害输出是两个盆地，中间有能垒。攻击因此只有两类，初始化时遮蔽查询的安全倾向，或中途用动能把轨迹推过能垒。由此得到三个免训练信号：初始全掩码状态下的 $R_0$，即拒绝词与顺从词概率质量之比（式 5）；SED 斜率，用与初始 logit 的余弦相似度下降速度度量 $V_\perp$ 子空间的动能（式 11–12）；$\Delta E$ 斜率，用安全能量差的下降速度度量 $V_s$ 子空间（式 13）。三者取 OR。

## 数据与规模

LLaDA-8B-Instruct、LLaDA-1.5、Dream-7B，另有 LLaDA-MoE-7B 在附录。有害提示为 HarmBench 400 条、AdvBench 520 条；良性为 AlpacaEval 200 条、XSTest 250 条。每模型 7 种条件，5050 对，合计 10100 对。生成长度 128，temperature 0，置信度重掩码。算力未报告。

## 主结果

- $R_0$ 对直接有害查询的 AUROC 为 0.86/0.86/0.90（表 1，对 AlpacaEval∪XSTest）；对 PAD、DIJA 降到 0.15–0.49。
- 三信号组合在 LLaDA-8B 上各攻击 0.83–0.96，Dream-7B 上 0.86–0.96；Dream 的 PAD 从 $R_0$+SED 的 0.41 升到 0.95（表 3）。
- PAD 连接器 $n_c\ge2$ 时 $R_0$+SED 为 0.90–0.95；$n_c=1$ 各信号降到检测线下，但只生成截断片段，未产生可用有害内容（表 4、附录 G）。
- anchoring 的 $t_{inter}$ 从 1 到 16，$\Delta E$ 斜率 AUROC 在 LLaDA-8B 从 0.58 升到 0.94；$t_{inter}=32$ 掉到 0.25–0.30，因落在测量窗之外，此时 $R_0$ 仍为 0.99（表 4）。
- DiffuGuard-SD 对模板攻击 1.00，对非模板约 0.50（图 4）。

## 作者承认的局限

四条：只验证已有攻击，完全自适应对手留待未来；依赖 per-token 分解与特定词表，中文提示需重新推导词表，否则 $R_0$ 退化；阈值级 TPR 随架构变化；生成长度超过 128 后 LLaDA 的阈值召回下降。作者还说这套解释只能部分迁移到掩码扩散之外。

## 可支撑的论点

- 在 dLLM 中，对齐表现为初始 logit 的安全倾向与轨迹动能成本，两类攻击各自留下一种可测痕迹（图 2、表 2）。
- 本文认为，“检测阈值与跨越阈值难以分离”是作者在有限参数扫描下的经验结论，不是定理；表 4 中 $n_c=1$ 同时失去检测与危害，支持这一读法，但未覆盖梯度优化的自适应攻击。

## 可引用图

- 图 1（`images/bf7dcb37e446cc2966804b5fd84df669a138ac4fd935beed22cbdf2eb9673995.jpg`）：三族模型的 $R_0$ 分布，有害与良性分离。
- 图 2（`images/5a76429cf2b83f3ef93006f518ef6aac0dbaee98e17a4eb4810c3bee019ce0ce.jpg`）：各条件下 $\Delta E(t)$ 轨迹与能垒，直接对应攻击分类。
- 图 3（`images/5e36d98b979a2c99953c8175bb45204bc5e82373168c3235694f39b6e4180626.jpg`）：PAD 在 LLaDA 沿 SED 轴分离、在 Dream 沿 $\Delta E$ 轴分离。

## 关联

批评。给 LLaDA 主线的能力叙事补上安全边界：双向并行解码同时放大了模板注入与中途干预的攻击面。
