# Zhang et al. 2026 — A Dominant Self-Conditioning Direction Drives Repetition in Unconditional Continuous Diffusion Language Models

- 目录：`data/mineru/A_Dominant_Self_Conditioning_Direction_Drives_Repetition_in_Unconditional_Continuous_Diffu`
- 发表处：预印本（转换稿未标注会议或期刊；参考文献含 2026 年条目）
- 机构：Zhejiang University、Westlake University、Ant Group
- 类型：方法（机制分析 + 推理干预）

## 问题

连续扩散语言模型 ELF 在无条件生成时会重复词和短语，而常用的 Gen-PPL 反而给重复文本更低的困惑度，掩盖了问题。自回归重复的常见补救在 token 解码层，但连续扩散的重复信号在自条件化反馈里就已经形成。

## 方法

把每步去噪更新拆成自条件化响应 $s(u_k)$ 与去噪驱动 $f_k$，在不动点附近线性化，得到收缩 Jacobian 的主特征方向 $v_1$。用 Full-SC 轨迹中 REP-4 最高与最低的尾部分组，取两组自条件化反馈均值之差作为重复方向 $d$；推理时每步把 $\lambda d$ 从反馈中减掉，$d$ 只估计一次，不训练。主设置 $N=4096$、$q=1/4$、$\lambda=1/2$，在 ELF-B/M/L、LangFlow、Plaid 上测试。

## 数据与规模

每个种子 1,024 条无条件样本，5 个种子；64 步 SDE，初始噪声 $\sigma=2.0$、churn $\gamma=1.0$、SC-CFG 尺度 $w=3$；重复阈值取 BBC/XSum 的 REP-4 95 分位 1.92%；校准 4,096 条。模型参数量与训练算力未报告。

## 主结果

- ELF-B：REP-4 从 7.28% 降到 4.48%，重复样本占比 90.00%→74.02%，Grammar 80.21→80.57，Gen-PPL 20.24→23.66，MAUVE 23.63→19.74。表 1。
- ELF-M：REP-4 2.99%→1.79%；ELF-L：2.50%→1.58%（用 ELF-B 的方向 $d_B$）。表 1。
- LangFlow：REP-4 3.98%→2.72%；Plaid：3.95%→2.82%。表 2。
- 把自条件化强度 $\alpha$ 从 0 调到 1，REP-4 与重复样本占比都上升；单独训练的不含自条件化模型几乎不重复。图 2。
- 谱隙 $\mu_1/\mu_2$ 从去噪进度 0.4 的 1.00 升到 0.8 的 3.04、0.9 的 2.95；$d$ 与 $v_1$ 的绝对余弦为 0.45–0.56，放大比 2.20。附录 B.3。

## 作者承认的局限

局部分析假设 Jacobian 对称、潜轨迹外生、驱动冻结，方向恢复还依赖两组只差在主模式的可分性，作者明确说不构成全局分解；$d$ 只是部分对齐 $v_1$；$\lambda$ 过大时单句质量下降且重复反弹。

## 可支撑的论点

- 在 ELF-B 无条件生成上，ACE 把 REP-4 从 7.28% 降到 4.48%，Grammar 从 80.21 升到 80.57，但 MAUVE 从 23.63 降到 19.74（表 1，64 步 SDE，5 种子）。
- 本文认为这说明去重复不是免费的质量提升：ACE 改善了句内语法与多样性，却让生成集分布更偏离参考；综述引用时应同时给出 REP-4 与 MAUVE，不能只报前者。

## 可引用图

- 图 1a（`images/aa430fc6ae92a7bd6c9a2da25ffefd51ee7c64d550bfdbb6054d2d18d1dd4416.jpg`）：同一噪声状态下 Full-SC 与 ACE 的生成对比，直接展示重复与否。
- 图 3（`images/a8b102a4a9daed5c9570c518b44a6a68980124d309f32f24d9dd66ea21c9db0b.jpg`）：从轨迹分组估计方向、再在每步减去该方向的流程，是 ACE 的机制总览。
- 图 4（`images/9aa28b4f1535358bce71b016e00589b96881ca675898f161e296413853bcea48.jpg`）：自条件化投影与 REP-4 的关系，能说明主方向与重复的对应。

## 关联

同期。它与 LLaDA 同期，但研究的是连续扩散分支的自条件化重复；LLaDA 的离散掩码路线不用 self-conditioning，因此这条批评不直接落在 LLaDA 上。
