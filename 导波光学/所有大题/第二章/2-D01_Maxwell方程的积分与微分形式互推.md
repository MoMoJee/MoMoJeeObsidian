# 2-D01 Maxwell方程的积分与微分形式互推

| 编号 | 优先级 | 相近题型可能性 | 零级题类 | 一级方向与知识点 | 二级方法 | 方法编号 |
|---|---|---|---|---|---|---|
| 2-D01 | P2 | 中（推断） | 推导证明 | 电磁场基础／积分定理与电荷守恒 | 散度定理和Stokes定理 | 2-M01 |

**来源与题目性质**：[[导波光学/作业/第二章/1|作业1原题]]（题干截图已核对）；新增互推与守恒证明为依原题扩展。原题纯表述部分作为推导的起点。

**优先级依据**：原作业1以写方程为主；开卷后机械背写价值下降，互推及守恒适合作为大题起步。

**纸面公式约定**：沿用 [[第二章_背诵清单]] 的 $e^{i\beta z-i\omega t}$；$k_0=\omega/c=2\pi/\lambda_0$，非磁性材料 $\varepsilon=\varepsilon_0n^2$。本题所需关系均在下文列出。

## 题目

分别写出 Maxwell 方程组的微分形式和积分形式，并用文字表述每一个方程的物理含义。

## 解题分析

Maxwell 方程组把电场、磁场以及它们的源——电荷和电流——统一联系起来。它有两种等价的写法：

- **微分形式**描述空间中每一点附近的局部关系；
- **积分形式**描述一条闭合曲线或一个闭合曲面所包围区域的整体关系。

本题采用导波光学中常用的宏观场量 $\vec{E}$、$\vec{D}$、$\vec{H}$ 和 $\vec{B}$，并与 [[2.1.1_麦克斯韦方程组物质方程与边值关系|麦克斯韦方程组、物质方程与边值关系]]、[[2.6.1 麦克斯韦方程组|麦克斯韦方程组的完整形式]] 中的记号保持一致。

### 一、法拉第电磁感应定律

**微分形式**：

$$
\boxed{\nabla\times\vec{E}=-\frac{\partial\vec{B}}{\partial t}}
$$

**积分形式**：

$$
\boxed{\oint_C\vec{E}\cdot\mathrm d\vec{l}
=-\iint_S\frac{\partial\vec{B}}{\partial t}\cdot\mathrm d\vec{S}}
$$

其中，闭合曲线 $C$ 是曲面 $S$ 的边界，即 $C=\partial S$。曲线的绕行方向和曲面法向满足右手定则。

**物理含义**：随时间变化的磁场会在周围产生==涡旋电场==。积分形式左边是电场沿闭合回路一周的环量，也就是该回路上的感应电动势；右边是穿过回路的磁通量变化率的负值。负号反映楞次定律：感应电场产生的作用总要阻碍原磁通量的变化。

### 二、安培—Maxwell 定律

**微分形式**：

$$
\boxed{\nabla\times\vec{H}=\vec{J}+\frac{\partial\vec{D}}{\partial t}}
$$

**积分形式**：

$$
\boxed{\oint_C\vec{H}\cdot\mathrm d\vec{l}
=\iint_S\left(\vec{J}+\frac{\partial\vec{D}}{\partial t}\right)
\cdot\mathrm d\vec{S}}
$$

也可以把右边拆开写成

$$
\oint_C\vec{H}\cdot\mathrm d\vec{l}
=\iint_S\vec{J}\cdot\mathrm d\vec{S}
+\frac{\mathrm d}{\mathrm dt}\iint_S\vec{D}\cdot\mathrm d\vec{S}.
$$

**物理含义**：传导电流 $\vec{J}$ 和随时间变化的电场都会在周围产生==涡旋磁场==。其中 $\partial\vec{D}/\partial t$ 称为位移电流密度。它说明即使某处没有真实电荷穿过，只要电场随时间变化，仍然可以激发磁场。例如电容器两极板之间没有传导电流，但变化的电场仍能使磁场连续存在。

### 三、电场的高斯定律

**微分形式**：

$$
\boxed{\nabla\cdot\vec{D}=\rho}
$$

**积分形式**：

$$
\boxed{\oint_{\partial V}\vec{D}\cdot\mathrm d\vec{S}
=\iiint_V\rho\,\mathrm dV=Q_{\mathrm{in}}}
$$

这里 $\partial V$ 表示包围体积 $V$ 的闭合曲面，$Q_{\mathrm{in}}$ 是该闭合曲面内的总自由电荷。

**物理含义**：自由电荷是电位移矢量 $\vec{D}$ 的==通量源==。一个闭合曲面向外穿出的电位移通量，等于曲面内部所包含的自由电荷总量。若局部有正电荷，电位移线可从那里发出；若有负电荷，电位移线可在那里终止。

### 四、磁场的高斯定律

**微分形式**：

$$
\boxed{\nabla\cdot\vec{B}=0}
$$

**积分形式**：

$$
\boxed{\oint_{\partial V}\vec{B}\cdot\mathrm d\vec{S}=0}
$$

**物理含义**：磁场是==无散场==，不存在孤立的磁荷，也就没有只作为磁感线起点或终点的“磁单极子”。磁感线总是闭合的，因此穿入任意闭合曲面的磁通量与穿出该曲面的磁通量恰好抵消，净磁通量为零。

### 五、两种形式之间的对应关系

前两条旋度方程可用 Stokes 定理在微分形式与积分形式之间转换：

$$
\iint_S(\nabla\times\vec{A})\cdot\mathrm d\vec{S}
=\oint_C\vec{A}\cdot\mathrm d\vec{l}.
$$

后两条散度方程可用 Gauss 散度定理转换：

$$
\iiint_V(\nabla\cdot\vec{A})\,\mathrm dV
=\oint_{\partial V}\vec{A}\cdot\mathrm d\vec{S}.
$$

因此，微分形式和积分形式不是两套不同的规律，而是从“局部”和“整体”两个角度表述同一组电磁场基本定律。

> **结论**：变化的磁场产生涡旋电场，传导电流和变化的电场产生涡旋磁场；自由电荷是电场的源，而磁场没有散度源。这四条规律共同构成 Maxwell 方程组。


## 开卷推导补全：如何从一种形式得到另一种

固定闭合曲线 $C=\partial S$ 与面法线按右手定则配对，闭合曲面取向外法线。使用
$$
\oint_C\vec A\cdot d\vec l=\iint_S(\nabla\times\vec A)\cdot d\vec S,\qquad
\oiint_{\partial V}\vec A\cdot d\vec S=\iiint_V\nabla\cdot\vec A\,dV.
$$
将 $\nabla\times\vec E=-\partial_t\vec B$ 在固定面上积分，用左式把旋度通量换成环流，得
$$
\oint_C\vec E\cdot d\vec l=-\frac d{dt}\iint_S\vec B\cdot d\vec S.
$$
将 $\nabla\times\vec H=\vec J+\partial_t\vec D$ 作同样处理，得
$$
\oint_C\vec H\cdot d\vec l=\iint_S\vec J\cdot d\vec S+\frac d{dt}\iint_S\vec D\cdot d\vec S.
$$
将 $\nabla\cdot\vec D=\rho_f$、$\nabla\cdot\vec B=0$ 分别在体积内积分，用散度定理，得
$$
\oiint_{\partial V}\vec D\cdot d\vec S=\iiint_V\rho_f\,dV,
\qquad \oiint_{\partial V}\vec B\cdot d\vec S=0.
$$
反向证明时，把积分式用同样定理改成体积分或面积分；由于所选区域任意，被积函数相等，便回到微分形式。

若要求进一步证明电荷守恒，对 Ampere–Maxwell 式取散度：
$$
0=\nabla\cdot(\nabla\times\vec H)=\nabla\cdot\vec J+\partial_t(\nabla\cdot\vec D)
=\nabla\cdot\vec J+\partial_t\rho_f.
$$
所以 $\boxed{\nabla\cdot\vec J+\partial_t\rho_f=0}$。这段也是预习笔记2.1.1中的推导，单独成一道大题的可能性低，作为第一问或中间步骤更合适。
