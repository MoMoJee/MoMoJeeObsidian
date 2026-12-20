# 3-D03 由Ex为零证明TE并恢复磁场

| 项目         | 内容                                                                       |
| ---------- | ------------------------------------------------------------------------ |
| 编号         | 3-D03                                                                    |
| 优先级        | P1                                                                       |
| 相同或相近题型可能性 | 高（整理者依据资料推断）                                                             |
| 零级分类       | 推导证明                                                                     |
| 一级分类       | 平板场分量／TE性质                                                               |
| 二级分类       | 旋度分量逐项约束再恢复场                                                             |
| 方法编号       | 3-M03                                                                    |
| 题目性质       | 原题整理                                                                     |
| 来源         | [[例题_由电场分量证明TE模并求磁场]]；原始手写随笔[[导波光学/和书本20页有点关系的例题，可以结合公式3_2_8和3_2_10去证明]] |

**排序依据**：根目录真实手写证明题，后续已有重点专题解答，可与场方程大题组合。


## 二、整理后的题目与符号

在无源、各向同性、非磁性普通介质平面波导中，设

$$
n=n(x),\qquad \varepsilon(x)=\varepsilon_0n^2(x),\qquad \mu=\mu_0.
$$

考虑沿 $y$ 不变、沿 $+z$ 传播的非零模式，空间相量写成

$$
\vec E(x,z)=
\left[\hat e_y\psi(x)+\hat e_z\varphi(x)\right]e^{i\beta z},
$$

$$
\vec H(x,z)=
\left[\hat e_xh_x(x)+\hat e_yh_y(x)+\hat e_zh_z(x)\right]e^{i\beta z}.
$$

其中，$\hat e_x,\hat e_y,\hat e_z$ 是三个坐标方向的单位矢量；$\psi$ 是电场的 $y$ 向振幅，$\varphi$ 是电场的 $z$ 向振幅，单位均为 $\mathrm{V/m}$；$h_x,h_y,h_z$ 是磁场振幅，单位为 $\mathrm{A/m}$。$n$ 为无量纲折射率，$\varepsilon$ 为绝对介电常数（$\mathrm{F/m}$），$\mu_0$ 为真空磁导率（$\mathrm{H/m}$），$\varepsilon_0$ 为真空介电常数。$\beta$ 为纵向传播常数（$\mathrm{m^{-1}}$），$\omega$ 为角频率（$\mathrm{rad/s}$），$i^2=-1$。

本题普通正向传播模式取 $\beta>0$，光频场有 $\omega>0$，介质中 $\varepsilon(x)>0$。下面用到的是它们均不为零。

求证：

$$
\boxed{
h_x(x)=-\frac{\beta}{\omega\mu_0}\psi(x),\qquad
h_y(x)=0,\qquad
h_z(x)=-\frac{i}{\omega\mu_0}\frac{d\psi}{dx}
}
$$

以及

$$
\boxed{\varphi(x)=0,\quad \text{该模式为 TE 模。}}
$$

## 三、先抓住题目真正给出的条件

从电场表达式可以直接读出

$$
E_x=0,\qquad E_y=\psi(x)e^{i\beta z},\qquad
E_z=\varphi(x)e^{i\beta z}.
$$

这里还不能直接认定它为 TE 模。**TE 的定义是相对于传播方向 $z$，电场没有纵向分量，即 $E_z=0$。** 题设给出的 $E_x=0$，还需要通过场方程推出 $E_z=0$。

因为各振幅只随 $x$ 变化、所有分量都有同一个传播因子，所以计算时使用

$$
\frac{\partial}{\partial y}=0,\qquad
\frac{\partial}{\partial z}\longrightarrow i\beta.
$$

例如 $\partial_zE_y=i\beta\psi(x)e^{i\beta z}$。下面先展开一次传播因子的求导与约去过程；其余各步也按同样方法转成振幅方程。

## 四、详细证明

### 1. 由 $E_x=0$ 推出 $h_y=0$

采用 $e^{-i\omega t}$ 时间约定时，无源介质中的麦克斯韦旋度方程为

$$
\nabla\times\vec E=i\omega\mu_0\vec H,\qquad
\nabla\times\vec H=-i\omega\varepsilon(x)\vec E.
$$

**① “取第二式的 $x$ 分量”是什么意思？**

第二式是 $\nabla\times\vec H=-i\omega\varepsilon\vec E$，两边都是矢量。矢量相等，要求两边沿 $x,y,z$ 三个方向的分量分别相等。这里先比较两边沿 $x$ 方向的分量，因为题目已经给出 $E_x=0$，这样可以直接约束磁场。

先把左边的旋度展开：

$$
\begin{aligned}
\nabla\times\vec H
={}&\hat e_x\left(\frac{\partial H_z}{\partial y}
-\frac{\partial H_y}{\partial z}\right)\\
&+\hat e_y\left(\frac{\partial H_x}{\partial z}
-\frac{\partial H_z}{\partial x}\right)\\
&+\hat e_z\left(\frac{\partial H_y}{\partial x}
-\frac{\partial H_x}{\partial y}\right).
\end{aligned}
$$

右边则展开为

$$
-i\omega\varepsilon\vec E
=\hat e_x(-i\omega\varepsilon E_x)
+\hat e_y(-i\omega\varepsilon E_y)
+\hat e_z(-i\omega\varepsilon E_z).
$$

比较两边乘在 $\hat e_x$ 前面的系数，就得到

$$
\boxed{
\frac{\partial H_z}{\partial y}-\frac{\partial H_y}{\partial z}
=-i\omega\varepsilon E_x.
}
$$

==这里取的是整个旋度 $\nabla\times\vec H$ 的 $x$ 分量；它由 $H_z,H_y$ 的导数组成，不能把它直接当成 $H_x$。== 这条式子就是麦克斯韦方程的分量形式，可以在上述时间约定和介质条件下直接使用。

**② 代入“沿 $y$ 不变”和“$E_x=0$”。**

沿 $y$ 不变，表示 $\partial H_z/\partial y=0$；又由题设 $E_x=0$，所以

$$
0-\frac{\partial H_y}{\partial z}
=-i\omega\varepsilon\cdot0=0.
$$

于是只剩下 $H_y$ 的纵向导数需要处理。

**③ 对传播因子求导，再约去公共因子。**

题目中的完整磁场分量与它的横截面振幅分别为

$$
H_y(x,z)=h_y(x)e^{i\beta z}.
$$

$h_y(x)$ 只随 $x$ 变化，对 $z$ 求导时保持不变。因此

$$
\frac{\partial H_y}{\partial z}
=h_y(x)\frac{\partial e^{i\beta z}}{\partial z}
=i\beta h_y(x)e^{i\beta z}.
$$

代回上一步：

$$
-i\beta h_y(x)e^{i\beta z}=0.
$$

由于 $e^{i\beta z}\ne0$，可以约去这个公共传播因子，得到

$$
-i\beta h_y(x)=0.
$$

本题 $\beta\ne0$，所以

$$
\boxed{h_y(x)=0.}
$$

**与教材及背诵清单怎样对应？** 在沿 $y$ 不变、各分量含 $e^{i\beta z}$ 的条件下，磁场旋度的 $x$ 分量简化为

$$
-i\beta h_y=-i\omega\varepsilon e_x
\quad\Longleftrightarrow\quad
\beta h_y=\omega\varepsilon e_x.
$$

这里 $e_x$ 表示提出传播因子后的电场 $x$ 向振幅，本题 $e_x=0$。教材式（3-2-10）写成 $i\beta H_y=i\omega\varepsilon E_x$，其中教材的 $H_y,E_x$ 指模式场振幅。背诵清单中已标为背诵的 $E_x=\beta H_y/(\omega\varepsilon)$，与这一关系等价，见 [[背诵_TE与TM模场分量及第三四章通用关系#二、【背诵】由主场恢复其他场分量的四个公式|TE、TM 场分量背诵公式]]。本题就是用这个关系，由 $e_x=0$ 推出 $h_y=0$。

### 2. 再由 $h_y=0$ 推出 $\varphi=0$

继续看磁场旋度方程的 $z$ 分量，即教材式（3-2-6）：

$$
\frac{\partial H_y}{\partial x}-\frac{\partial H_x}{\partial y}
=-i\omega\varepsilon E_z.
$$

沿 $y$ 不变，约去公共传播因子后，有

$$
\frac{dh_y}{dx}=-i\omega\varepsilon(x)\varphi(x).
$$

上一步已经证明 $h_y(x)$ 处处为零，它的导数也为零，因此

$$
0=-i\omega\varepsilon(x)\varphi(x).
$$

由于 $\omega\ne0$、$\varepsilon(x)\ne0$，得到

$$
\boxed{\varphi(x)=0.}
$$

因此 $E_z=0$，电场完全沿 $y$ 方向，垂直于传播方向 $z$，该模式为 ==TE 模==。

### 3. 求 $h_x(x)$

上面用了两次 $\nabla\times\vec H=-i\omega\varepsilon(x)\vec E.$
现在要用 $\nabla\times\vec E=i\omega\mu_0\vec H$

同理，电场旋度方程的 $x$ 分量为

$$
\frac{\partial E_z}{\partial y}-\frac{\partial E_y}{\partial z}
=i\omega\mu_0H_x.
$$

沿 $y$ 不变，约去公共传播因子后得到

$$
-i\beta\psi=i\omega\mu_0h_x.
$$

等价地，用教材式（3-2-8）写成

$$
i\beta\psi=-i\omega\mu_0h_x.
$$

解得

$$
\boxed{h_x(x)=-\frac{\beta}{\omega\mu_0}\psi(x).}
$$

### 4. 求 $h_z(x)$

现在仍旧用 $\nabla\times\vec E=i\omega\mu_0\vec H$

电场旋度方程的 $z$ 分量为

$$
\frac{\partial E_y}{\partial x}-\frac{\partial E_x}{\partial y}
=i\omega\mu_0H_z.
$$

用 $E_x=0$ 并约去公共因子，即得教材式（3-2-5）在本题中的形式：

$$
\frac{d\psi}{dx}=i\omega\mu_0h_z.
$$

注意 $1/i=-i$，所以

$$
\boxed{h_z(x)=\frac{1}{i\omega\mu_0}\frac{d\psi}{dx}
=-\frac{i}{\omega\mu_0}\frac{d\psi}{dx}.}
$$

于是全部电磁场可写成

$$
\boxed{\vec E=\hat e_y\psi(x)e^{i\beta z},}
$$

$$
\boxed{
\vec H=\left[
-\hat e_x\frac{\beta}{\omega\mu_0}\psi(x)
-\hat e_z\frac{i}{\omega\mu_0}\frac{d\psi}{dx}
\right]e^{i\beta z}.
}
$$

## 五、考场上可以怎样写

在题面采用上述一维模式与时间约定的前提下，写出下面四个关系即可完成证明：

$$
\begin{aligned}
E_x=0
&\xRightarrow{\text{式（3-2-10）}}
i\beta h_y=i\omega\varepsilon E_x=0
\ \Rightarrow\ h_y=0,\\[4pt]
\frac{dh_y}{dx}=0
&\xRightarrow{\text{式（3-2-6）}}
-i\omega\varepsilon\varphi=0
\ \Rightarrow\ \varphi=0.
\end{aligned}
$$

故 $E_z=0$，该波为 TE 波。再由式（3-2-8）及式（3-2-5），

$$
h_x=-\frac{\beta}{\omega\mu_0}\psi,\qquad
h_z=\frac{1}{i\omega\mu_0}\psi'
=-\frac{i}{\omega\mu_0}\psi'.
$$

其中 $\psi'=d\psi/dx$。说明 $\beta,\omega,\varepsilon$ 不为零，证明即完整。

## 六、这道题容易卡住的地方

### 1. 提示的两条公式是否足够

文件名提示的式（3-2-8）用于求 $h_x$，式（3-2-10）用于证明 $h_y=0$。要写全证明，还要用式（3-2-6）证明 $\varphi=0$，用式（3-2-5）求 $h_z$。

| 教材公式 | 本题中的作用 |
| --- | --- |
| （3-2-10）$i\beta H_y=i\omega\varepsilon E_x$ | 由已知 $E_x=0$，推出 $h_y=0$ |
| （3-2-6）$dH_y/dx=-i\omega\varepsilon E_z$ | 由 $h_y=0$，推出 $\varphi=0$ |
| （3-2-8）$i\beta E_y=-i\omega\mu_0H_x$ | 求 $h_x$ |
| （3-2-5）$dE_y/dx=i\omega\mu_0H_z$ | 求 $h_z$ |

表中教材符号 $E_y,H_y$ 等指已提出传播因子的模式场振幅，代入本题时分别对应 $\psi,h_y$ 等。

### 2. 为什么 TE 波仍然可以有 $H_z$

TE 中的“横向”描述的是电场：$E_z=0$。磁场可以有纵向分量 $H_z$。本题保留下来的分量为

$$
(E_y,H_x,H_z).
$$

若电场、磁场都没有纵向分量，才是 TEM 的条件。不能在看到 TE 后就把 $H_z$ 也设成零。

### 3. 能否先用电场旋度的 $y$ 分量证明 $\varphi=0$

这一分量给出

$$
-\frac{d\varphi}{dx}=i\omega\mu_0h_y.
$$

即使已经得到 $h_y=0$，它也只能立即推出 $\varphi'=0$，即 $\varphi$ 为常数。要直接排除非零常数，使用上面磁场旋度的 $z$ 分量最清楚。

### 4. $\psi(x)$ 是任意函数吗

题目既然称它为电磁波，就默认它满足全部麦克斯韦方程。除了上面求出的分量关系，剩余方程还要求

$$
\boxed{
\psi''(x)+\left[k_0^2n^2(x)-\beta^2\right]\psi(x)=0,
\qquad k_0=\frac{\omega}{c}.
}
$$

$k_0$ 是真空波数，$c$ 是真空光速。实际模式还需满足相应边界条件。这些条件用于进一步求 $\psi$ 和允许的 $\beta$；本题要求的场分量关系与 TE 性质，已经在第四节证明完毕。

> [!example] 用电位移散度独立验算 $\varphi=0$
> 无自由电荷时，$\nabla\cdot\vec D=0$，其中 $\vec D=\varepsilon(x)\vec E$。由于 $E_x=0$、沿 $y$ 不变，
> $$
> \nabla\cdot\vec D
> =\frac{\partial(\varepsilon E_x)}{\partial x}
> +\frac{\partial(\varepsilon E_y)}{\partial y}
> +\frac{\partial(\varepsilon E_z)}{\partial z}
> =i\beta\varepsilon(x)\varphi(x)e^{i\beta z}=0.
> $$
> 在 $\beta\ne0$、$\varepsilon(x)\ne0$ 下，同样得到 $\varphi=0$。即使折射率随 $x$ 变化也适用，因为 $\varepsilon E_x$ 本身为零。
