# 4-D08 非对称TE与TM截止厚度差

| 项目 | 内容 |
| --- | --- |
| 编号 | 4-D08 |
| 优先级 | P1 |
| 相近题型可能性 | 高，依据课程材料推断 |
| 零级题类 | 推导证明 |
| 一级方向与知识点 | 非对称金属波导：衬底截止与偏振分离 |
| 二级方法 | 取N等于衬底折射率后相减 |
| 方法编号 | 4-M05 |
| 来源 | [[习题 4.3]]；[[导波光学/习题答案/导波光学第四章习题答案\|参考答案]]第3题。题干与已写解答复制并校核。 |

**优先级依据**：本章正式作业；题中本征式和截止式已标“背诵”，适于组成一道完整推导大题。

## 题目

3. 从非对称金属包层介质波导的本征值出发，说明为什么与全介质波导相比，金属包层介质波导中，同阶次的 TE 模和 TM 模的色散曲线相隔较远？

## 解题分析

截图中的“从本征值出发”，具体可按讲义的**本征值方程**展开。本征值是满足两道界面条件的传播常数，方程中两个反正切项分别记录两道界面的相位要求。金属的负电容率会使 TM 的金属界面项取负值，TE 对应项仍为正值，因此两种偏振的相位条件差异增大。

为把这个原因写成可以直接比较的公式，按老师参考答案和 [[4.3.2_普通导模的传播常数与截止|4.3 的截止推导]]，先求同阶普通模式的截止厚度差，再对照讲义色散图。

### 一、明确三层结构和本征方程

取 $x$ 为厚度方向，$z$ 为传播方向。芯层在 $0<x<w$，其相对电容率为 $\varepsilon_{1r}$；下衬底在 $x<0$，为普通介质 $\varepsilon_{2r}$；上包层在 $x>w$，为金属。先忽略金属损耗，取 $\tilde\varepsilon_{3r}\approx\varepsilon_{3R}<0$。普通导模所用介质满足 $\varepsilon_{1r}>\varepsilon_{2r}>0$。

讲义本征方程为（背诵）

$$
\boxed{\kappa w=m\pi+
\arctan\left(c_{12}\frac P\kappa\right)+
\arctan\left(c_{13}\frac q\kappa\right).}
$$

| 符号 | 含义 |
| --- | --- |
| $w$ | 芯层全厚度 |
| $m$ | 整数模阶，用来记录不同相位分支 |
| $\beta$ | 沿 $z$ 的传播常数，单位 $\mathrm{m^{-1}}$ |
| $k_0=2\pi/\lambda_0=\omega/c$ | 真空波数；$\lambda_0$ 为真空波长，$\omega$ 为角频率，$c$ 为真空光速 |
| $N=\beta/k_0$ | 模式有效折射率，描述整个模式的沿面相位变化 |
| $\kappa=\sqrt{k_0^2\varepsilon_{1r}-\beta^2}$ | 芯层横向振荡波数 |
| $P=\sqrt{\beta^2-k_0^2\varepsilon_{2r}}$ | 向衬底衰减的常数 |
| $q=\sqrt{\beta^2-k_0^2\varepsilon_{3R}}$ | 向金属衰减的常数 |

$\kappa,P,q$ 单位均为 $\mathrm{m^{-1}}$，因此 $\kappa w$、$P/\kappa$、$q/\kappa$ 都无单位。$c_{12},c_{13}$ 是无单位界面系数。$\arctan$ 表示反正切，以下取主值，模阶分支由 $m\pi$ 表示。

这些量的空间含义与两个反正切的推导见 [[4.3.1_三层结构与模式本征方程|三层结构和本征方程]]；$N$ 的解释见 [[3.1_有效折射率N的直观理解|有效折射率]]。

### 二、TE 与 TM 的差别怎样进入方程

TE 以 $E_y$ 为主分量，界面上 $E_y$ 及其横向导数连续，所以（背诵）

$$
c_{12}=c_{13}=1\qquad(\mathrm{TE}).
$$

TM 以 $H_y$ 为主分量，界面上 $H_y$ 连续，切向电场 $E_z$ 连续。因为

$$
E_z=\frac{i}{\omega\varepsilon_0\varepsilon_r}\frac{dH_y}{dx},
$$

连续的导数量是 $(1/\varepsilon_r)dH_y/dx$，因此（背诵）

$$
c_{12}=\frac{\varepsilon_{1r}}{\varepsilon_{2r}}>0,\qquad
c_{13}=\frac{\varepsilon_{1r}}{\varepsilon_{3R}}<0
\qquad(\mathrm{TM}).
$$

这里 $E_y,H_y$ 是电场、磁场的 $y$ 分量，$E_z$ 为沿传播方向的电场；$\varepsilon_0$ 是真空电容率，$i^2=-1$。TE、TM 分别表示纵向电场、纵向磁场为零。场分量说明见 [[3.2.1_一般平面波导中模式的种类，平面波导中的TE模与TM模|平面波导 TE、TM]]，加权导数条件见 [[4.3.1_三层结构与模式本征方程#四、TM 模为什么要在每项前乘一个 $c$|TM 界面条件]]。

因此同一金属界面的两项分别为

$$
\arctan\frac q\kappa>0\quad(\mathrm{TE}),\qquad
\arctan\left(\frac{\varepsilon_{1r}}{\varepsilon_{3R}}\frac q\kappa\right)<0
\quad(\mathrm{TM}).
$$

==金属使两种偏振在上界面的相位项分处零的两侧==，这是曲线分离的主要来源。

### 三、取截止条件，求同阶模式的截止厚度

对普通芯层导模，芯层要振荡、衬底要衰减，故
（背诵）
$$
\sqrt{\varepsilon_{2r}}<N<\sqrt{\varepsilon_{1r}}.
$$

当 $N\to\sqrt{\varepsilon_{2r}}$ 时，$P\to0$，衬底中的衰减长度 $1/P$ 增大到无穷，束缚条件达到边界。这就是普通导模的截止，见 [[4.3.2_普通导模的传播常数与截止#三、截止时究竟是哪一边不再束缚|截止的物理意义]]。

在截止点，把 $\beta^2=k_0^2\varepsilon_{2r}$ 代回三个横向量：

$$
\kappa_c=k_0\sqrt{\varepsilon_{1r}-\varepsilon_{2r}},\qquad
P_c=0,\qquad
q_c=k_0\sqrt{\varepsilon_{2r}-\varepsilon_{3R}}.
$$

下标 $c$ 表示截止值。$P_c=0$ 使本征方程的衬底界面项直接等于零，因而

$$
\kappa_c w_c=m\pi+\arctan\left(c_{13}\frac{q_c}{\kappa_c}\right).
$$

TE 代入 $c_{13}=1$：（背诵）

$$
\boxed{w_c^{\mathrm{TE}}=
\frac{m\pi+\arctan\sqrt{\dfrac{\varepsilon_{2r}-\varepsilon_{3R}}
{\varepsilon_{1r}-\varepsilon_{2r}}}}
{k_0\sqrt{\varepsilon_{1r}-\varepsilon_{2r}}}.}
$$

TM 代入 $c_{13}=\varepsilon_{1r}/\varepsilon_{3R}$：（背诵）

$$
\boxed{w_c^{\mathrm{TM}}=
\frac{m\pi+\arctan\left[\dfrac{\varepsilon_{1r}}{\varepsilon_{3R}}
\sqrt{\dfrac{\varepsilon_{2r}-\varepsilon_{3R}}
{\varepsilon_{1r}-\varepsilon_{2r}}}\right]}
{k_0\sqrt{\varepsilon_{1r}-\varepsilon_{2r}}}.}
$$

### 四、把两式相减，看清分离来自哪里

同阶意味着两式采用相同的 $m$，因此 $m\pi$ 相减抵消。又有 $\varepsilon_{3R}=-|\varepsilon_{3R}|$，反正切满足 $\arctan(-u)=-\arctan u$，得到

$$
\boxed{
\begin{aligned}
w_c^{\mathrm{TE}}-w_c^{\mathrm{TM}}
=\frac{1}{k_0\sqrt{\varepsilon_{1r}-\varepsilon_{2r}}}
\Bigg\{&\arctan\sqrt{\frac{\varepsilon_{2r}+|\varepsilon_{3R}|}
{\varepsilon_{1r}-\varepsilon_{2r}}}\\
&+\arctan\left[\frac{\varepsilon_{1r}}{|\varepsilon_{3R}|}
\sqrt{\frac{\varepsilon_{2r}+|\varepsilon_{3R}|}
{\varepsilon_{1r}-\varepsilon_{2r}}}\right]\Bigg\}>0.
\end{aligned}}
$$

两个正的反正切项**相加**，所以 TE 的截止厚度比同阶普通 TM 的大。固定 $k_0$ 时，讲义图中横坐标为 $k_0w$，截止厚度的差也就对应两支曲线起点的横向距离。

对通常所讨论的较大金属负电容率，$q_c/\kappa_c$ 可较大，TE 的金属界面项可接近 $\pi/2$；TM 对应项取负值，两者差异明显。这一解释直接来自相位项的符号和大小。

### 五、与全介质波导比较，并对照色散图

全介质波导的上包层有 $\varepsilon_{3r}>0$。其 TM 系数 $\varepsilon_{1r}/\varepsilon_{3r}$ 为正，所以 TE、TM 对应界面项都为正；两者差别来自正电容率比的大小。在弱导条件下，各层折射率接近，电容率比也接近 $1$，两条本征方程因而接近，同阶曲线间隔较小。第三章的比较见 [[3.2.2_2_模场阶次与TM模本征值方程#七、TE 与 TM 的直接比较|全介质 TE、TM 比较]]。

金属包层中，上界面 TM 系数改为负值，使两种偏振的界面相位条件差异明显增加。讲义所比较的典型参数下，同阶 TE、TM 色散曲线因此分开较远。

![[导波光学/教学讲义/images/6fd7782736a938d59f54830d22b3c78cadcc7fe20351be4dc0434bb2434bc2c1.jpg]]

图的横轴为 $k_0w$，纵轴为有效折射率 $N$。橙色虚线为 TE，蓝色实线为 TM。可比较图中的 $\mathrm{TE}_1$ 与 $\mathrm{TM}_1$：TM 起点更靠左，相同 $k_0w$ 下 TM 的 $N$ 更大，所以 $\beta=k_0N$ 也更大。图中最上方 $\mathrm{TM}_0$ 含表面波特征，需要按 [[4.3.3_TM0模从表面波到芯层导模|TM₀ 的特殊分支]]处理。

以上截止式用于有正截止厚度的普通模式分支。$m=0$ 的 TM 代入会得到负的形式厚度，它反映 $\mathrm{TM}_0$ 没有这类正厚度截止点。截止位置的计算说明曲线在端点附近的分离；整条曲线的形状由完整本征方程决定，讲义图也显示芯层较厚时普通模式逐渐靠近芯层折射率。

> **本题结论**：TE 和 TM 的本征方程差异来自电磁边界条件。金属 $\varepsilon_{3R}<0$ 使上界面 TE 相位项为正、TM 相位项为负，同阶截止厚度的差成为两个正反正切项之和。结合完整本征方程和讲义模式图，可解释本章典型金属包层结构中同阶 TE、TM 色散曲线间隔较大的特点。


参考核对：[[导波光学/习题答案/导波光学第四章习题答案.pdf|老师参考答案]]第 3 题。两项之和的推导与参考答案一致；对整条曲线的判断结合讲义给出的模式图。

公式对照：[[第四章_背诵清单]]。本页已列解题所需公式，打印时可直接使用。
