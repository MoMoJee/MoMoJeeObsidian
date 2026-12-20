# 4-D11 对称TE与TM截止公式及简并

| 项目 | 内容 |
| --- | --- |
| 编号 | 4-D11 |
| 优先级 | P1 |
| 相近题型可能性 | 高，依据课程材料推断 |
| 零级题类 | 推导证明 |
| 一级方向与知识点 | 对称双金属波导：N为零端点 |
| 二级方法 | 端点代入与反正切互余变换 |
| 方法编号 | 4-M05 |
| 来源 | [[习题 4.5]]；[[导波光学/习题答案/导波光学第四章习题答案\|参考答案]]第5题。题干与已写解答复制并校核。 |

**优先级依据**：本章正式作业；题中本征式和截止式已标“背诵”，适于组成一道完整推导大题。

## 题目

5. 从对称金属包层介质波导的本征值方程出发，推导的截止厚度公式 (4-4-4) 和式 (4-4-5)。

截图中的“推导的”按原文保留。题意为：由对称波导本征方程，分别推导教材式 (4-4-4) 的 TE 截止厚度与式 (4-4-5) 的 TM 截止厚度。

## 解题分析

本题按 [[4.4.1_对称结构与模式本征方程|对称结构的本征方程]]和 [[4.4.2_TE与TM模的传播特征#三、截止厚度怎样由 $N=0$ 算出|4.4 的截止推导]]计算。两侧金属相同，因此两个界面相位项合并为两倍反正切。代入本节普通模式的截止条件 $N=0$ 后，TE 可以直接整理；TM 还需要处理负电容率带来的负号。

### 一、写出本征方程并解释符号

芯层为相对电容率 $\varepsilon_{1r}>0$ 的介质，全厚度为 $w$；两侧是相同金属，忽略损耗后取 $\varepsilon_{2R}<0$。层号与前一节非对称结构不同，本题下标 $2R$ 专用于金属。

统一本征方程为（背诵）

$$
\boxed{\kappa w=m\pi+2\arctan\left(c\frac P\kappa\right).}
$$

其中

$$
\kappa=k_0\sqrt{\varepsilon_{1r}-N^2},\qquad
P=k_0\sqrt{N^2-\varepsilon_{2R}},\qquad
c=
\begin{cases}
1,&\mathrm{TE},\\
\varepsilon_{1r}/\varepsilon_{2R},&\mathrm{TM}.
\end{cases}
$$

- $N=\beta/k_0$ 为模式有效折射率，$\beta$ 为沿波导传播方向的传播常数。
- $k_0=2\pi/\lambda_0$ 为真空波数，$\lambda_0$ 为真空波长。
- $\kappa$ 控制芯层内的横向振荡，$P$ 控制向金属内部的衰减，均以 $\mathrm{m^{-1}}$ 计。
- $m$ 为模阶分支的整数标记，$\arctan$ 为反正切主值。
- 本征式中的 $c$ 是无单位界面系数。

TE、TM 系数不同的原因是边界导数量不同：TE 的电场主分量及其导数连续，TM 的磁场主分量与电容率加权后的导数连续。具体见 [[4.4.1_对称结构与模式本征方程#三、TE 与 TM 为什么用不同的 $c$|界面系数的来源]]。

### 二、解释为什么本题的截止条件取 $N=0$

普通芯层导模要求 $\kappa$ 为实数，故 $N<\sqrt{\varepsilon_{1r}}$。金属中的

$$
P=k_0\sqrt{N^2+|\varepsilon_{2R}|}
$$

对实数 $N$ 始终为正，因此两侧金属都可以容纳衰减场。本结构的普通模式范围为

$$
0<N<\sqrt{\varepsilon_{1r}}.
$$

讲义取其下端点

$$
\boxed{N\to0,\qquad\beta=k_0N\to0}
$$

作为普通模式的截止边界。前一节非对称波导有介质衬底，截止点由 $P\to0$ 给出 $N\to n_2$；本题两侧均为负电容率金属，采用本节自己的 $N=0$ 边界。解释见 [[4.4.2_TE与TM模的传播特征#一、为何普通导模区间下界变成 $N=0$|对称波导的普通模式范围]]。

在截止点

$$
\kappa_c=k_0\sqrt{\varepsilon_{1r}},\qquad
P_c=k_0\sqrt{|\varepsilon_{2R}|}.
$$

下标 $c$ 表示取截止值，$w_c$ 是相应芯层厚度。

### 三、推导 TE 截止厚度，即式 (4-4-4)

TE 的 $c=1$。将截止值代入本征方程：

$$
k_0\sqrt{\varepsilon_{1r}}\,w_c^{\mathrm{TE}}
=m\pi+2\arctan\frac{k_0\sqrt{|\varepsilon_{2R}|}}
{k_0\sqrt{\varepsilon_{1r}}}.
$$

反正切内约去 $k_0$，再把整个方程除以 $k_0\sqrt{\varepsilon_{1r}}$：

$$
\boxed{
w_c^{\mathrm{TE}}=
\frac{m\pi}{k_0\sqrt{\varepsilon_{1r}}}
+\frac{2}{k_0\sqrt{\varepsilon_{1r}}}
\arctan\sqrt{\frac{|\varepsilon_{2R}|}{\varepsilon_{1r}}}
}\tag{4-4-4}
$$

这就是教材的 TE 截止厚度公式，$m=0,1,2,\ldots$。

### 四、推导 TM 截止厚度，即式 (4-4-5)

TM 的 $c=\varepsilon_{1r}/\varepsilon_{2R}$。同样代入 $N=0$：

$$
k_0\sqrt{\varepsilon_{1r}}\,w_c^{\mathrm{TM}}
=m\pi+2\arctan\left[
\frac{\varepsilon_{1r}}{\varepsilon_{2R}}
\sqrt{\frac{|\varepsilon_{2R}|}{\varepsilon_{1r}}}\right].
$$

先处理方括号内的负号。因为 $\varepsilon_{2R}=-|\varepsilon_{2R}|$，有

$$
\frac{\varepsilon_{1r}}{\varepsilon_{2R}}
\sqrt{\frac{|\varepsilon_{2R}|}{\varepsilon_{1r}}}
=-\frac{\varepsilon_{1r}}{|\varepsilon_{2R}|}
\sqrt{\frac{|\varepsilon_{2R}|}{\varepsilon_{1r}}}
=-\sqrt{\frac{\varepsilon_{1r}}{|\varepsilon_{2R}|}}.
$$

再用 $\arctan(-u)=-\arctan u$，得到

$$
k_0\sqrt{\varepsilon_{1r}}\,w_c^{\mathrm{TM}}
=m\pi-2\arctan\sqrt{\frac{\varepsilon_{1r}}{|\varepsilon_{2R}|}}.
$$

教材使用的反正切恒等式为

$$
\arctan u+\arctan\frac1u=\frac\pi2\qquad(u>0).
$$

$u$ 是这里的正自变量简称。可把它理解为两个互余锐角：若某锐角的正切为 $u$，其余角的正切为 $1/u$，所以两个反正切之和为 $\pi/2$。本题取 $u=\sqrt{|\varepsilon_{2R}|/\varepsilon_{1r}}$，于是

$$
\arctan\sqrt{\frac{\varepsilon_{1r}}{|\varepsilon_{2R}|}}
=\frac\pi2-\arctan\sqrt{\frac{|\varepsilon_{2R}|}{\varepsilon_{1r}}}.
$$

代回并逐项展开：

$$
\begin{aligned}
k_0\sqrt{\varepsilon_{1r}}\,w_c^{\mathrm{TM}}
&=m\pi-2\left[\frac\pi2-
\arctan\sqrt{\frac{|\varepsilon_{2R}|}{\varepsilon_{1r}}}\right]\\
&=(m-1)\pi+2\arctan\sqrt{\frac{|\varepsilon_{2R}|}{\varepsilon_{1r}}}.
\end{aligned}
$$

所以

$$
\boxed{
w_c^{\mathrm{TM}}=
\frac{(m-1)\pi}{k_0\sqrt{\varepsilon_{1r}}}
+\frac{2}{k_0\sqrt{\varepsilon_{1r}}}
\arctan\sqrt{\frac{|\varepsilon_{2R}|}{\varepsilon_{1r}}}
}\tag{4-4-5}
$$

这就是教材的 TM 截止厚度式，用于 $m=1,2,\ldots$ 的 $N=0$ 端点。

### 五、检查结果的含义

**单位检查**：电容率比和反正切无单位，$1/k_0$ 为长度，两式都给出厚度。

**截止厚度简并**：把 TE 式的模阶换成 $m-1$，所得公式恰与 TM 的 $m$ 阶一致：

$$
\boxed{w_c^{\mathrm{TM}_m}=w_c^{\mathrm{TE}_{m-1}},\qquad m\ge1.}
$$

例如 $\mathrm{TM}_1$ 与 $\mathrm{TE}_0$ 在相同厚度到达 $N=0$。这里“简并”描述截止厚度相同，两种模式在一般厚度处仍有各自的传播常数。

**TM₀ 的特殊性**：把 $m=0$ 形式代入 TM 式，得到负值；这是因为 $0<2\arctan\sqrt{|\varepsilon_{2R}|/\varepsilon_{1r}}<\pi$。物理厚度取正，因此 TM₀ 没有这个正厚度的 $N=0$ 截止点，它属于表面模，见 [[4.4.2_TE与TM模的传播特征#四、TM₀ 为什么是表面模|TM₀ 的表面模方程]]。

**TM₁ 的另一个分界**：本题式 (4-4-5) 给出 $N=0$ 的截止端点。讲义还讨论 TM₁ 在 $N=\sqrt{\varepsilon_{1r}}$ 的芯层场型转换厚度，两者含义各有定义，见 [[4.4.3_TM0与TM1表面波特征|TM₁ 的两类场型]]。


公式编号核对：[[导波光学/教材/导波光学(王建)#4.4 对称金属包层介质波导|教材 4.4]]。参考核对：[[导波光学/习题答案/导波光学第四章习题答案.pdf|老师参考答案]]第 5 题。

公式对照：[[第四章_背诵清单]]。本页已列解题所需公式，打印时可直接使用。
