# Li & Cai 2025 — Breaking AR's Sampling Bottleneck: Provable Acceleration via Diffusion Language Models

- 目录：`data/mineru/Li_2025_Breaking_AR_s_Sampling_Bottleneck_Provable_Acceleration_via_Diffusion_Language_Mod`
- 发表处：arXiv 预印本（2025 年 5 月，2025 年 12 月修订）
- 机构：未标注（致谢提到香港中文大学 Direct Grant 与 NSF DMS-2515333）
- 类型：方法（理论：掩码扩散采样收敛界）

## 问题

自回归生成必须逐 token 从左到右出，序列长 $L$ 就要 $L$ 次前向；掩码扩散可以每步并行解掩码多个位置，但理论上一直缺一个能覆盖"每步掩码远多于 1 个 token"的收敛保证。此前 Chen & Ying (2024) 的 TV/KL 分析只适用于平均每步掩码不足一个 token 的情形，与实际做法（每步揭开一大批）不符；Feng et al. (2025) 的 n-gram token 错误率界在 $n$ 增大时退化，甚至要求 $T\gg L$，界会变成空的。

## 方法

把训练与采样解耦，假定已给定掩码预测器 $\hat p$，只分析采样。前向按掩码大小表 $\{s_t\}$（$\sum_t s_t=L$）逐步随机加掩码；反向每步从当前掩码集中均匀抽 $s_t$ 个位置，用 $\hat p$ 独立采样后填入（式 6）。训练目标是掩码位置上的加权交叉熵（式 5），其极小元等于真实条件分布，因此训练误差 $\varepsilon_{\text{train}}$ 只是似然缺口。核心技术是一条按最大掩码数 $s_{\max}$ 递归的不等式：每步把要揭开的 $s_t$ 个位置拆成两批，用 KL 链式法则把跨批的依赖折算成互信息，递归减半直到 $s_{\max}=1$（此时误差为 0）。

## 数据与规模

无大规模实验。数值验证用 $K=10$、$L=100$ 的 Potts 链（相邻 token 耦合强度 $J$），直接用最优掩码预测器与均匀掩码表，KL 用蒙特卡洛估计。参数量、训练 token、算力未报告。

## 主结果

- 定理 1：$\mathbb{E}_M[\mathrm{KL}] \le \frac{2^{\lceil\log_2 s_{\max}\rceil}-1}{L}\sum_i I(X^{(i)};X^{(-i)})+\varepsilon_{\text{train}}$（式 8）。掩码表任意，$T<L$ 的情形被覆盖。
- 推论 1：掩码数大致均匀时（$s_t\asymp L/T$），误差化为 $\frac{C_1}{T}\sum_i I(X^{(i)};X^{(-i)})+\varepsilon_{\text{train}}$，即 $O(1/T)$；达到目标误差 $\varepsilon$ 约需 $O(1/\varepsilon)$ 步（不超过 $L$），且误差下限被 $\varepsilon_{\text{train}}$ 托住（式 9）。
- 定理 2：给出同阶下界（式 13），把互信息项细化为 $\sum_i\sum_j 2^{-j}\mathbb{E}[I(X^{(i)};X\circ W_j^{(-i)})]$，说明 $1/T$ 与线性互信息依赖在常数因子内不可改进。
- 与 Feng et al. (2025) 相比：其 TER 界为 $((n-1)/T)^{1/n}\log|\mathbb{X}|$，本文由式 9 推出的 TER 界为 $O(\log|\mathbb{X}|/T)$，对任意分布成立（式 11）。
- 数值：$T$ 变化时 log-log 斜率接近 $-1$；固定 $T=10$，误差随 $J$ 增大（互信息升高）近似线性上升。图 1(a)(b)。

## 作者承认的局限

- 只分析采样阶段，训练误差 $\varepsilon_{\text{train}}$ 作为给定项，尚未给出覆盖训练与采样的端到端保证（§6）。
- 下界并非对任意掩码表成立：例如 $s_1=s_{\max}$、其余 $s_t=1$ 时误差可忽略，式 13 不再适用；作者只对"平衡表"猜测上下界可匹配，并把它列为待做工作（§3.2 末）。
- 结论只针对掩码扩散，其他离散扩散的推广留待后续（§6）。

## 可支撑的论点

- 并行解码在理论上不必然损失质量：只要掩码表平衡，$T$ 步采样的 KL 误差按 $1/T$ 下降，$T$ 可以小于序列长度 $L$（定理 1、推论 1）。
- 误差的来源被定位为"真实联合分布"与"逐位独立乘积分布"之间的差距，因此数据内部互信息越高，同样步数下误差越大（式 8、图 1b）。
- 本文认为，这条界是上界而非实测，系数含 $\lceil\log_2 s_{\max}\rceil$ 与常数 $C_1$，不能直接用来预测 LLaDA 在具体 benchmark 上的质量差距。

## 可引用图

- 图 1(a)（`images/0fc3a71f833203ebd406d04e23979d2933a1c431d1b9234d5a3e0ee8ad19d613.jpg`）：KL 误差随迭代步数 $T$ 的 log-log 曲线，斜率约 $-1$，对应 $O(1/T)$。
- 图 1(b)（`images/94a4df1ddd1ba49bd61e86d43ed899ad1bc2ba7e2fc75587b1a4e07e02991af3.jpg`）：固定 $T=10$ 时误差与互信息的关系，近线性。

## 关联

同期理论支撑。它不研究 LLaDA 本体，而是给"每步并行揭开多个 token 仍能收敛"提供 $1/T$ 的界，正好回应综述里"扩散采样是否只是工程近似"的疑问；与 Feng et al. (2025) 的 n-gram 界构成同一时期的两种理论路线。
