# 2.1.4 电磁场和模式场的横向分量与纵向分量的关系（预习笔记） {#srcsample}


> **提示 · 本节要解决的问题**

> 
> 一个电磁场共有 $E_x,E_y,E_z,H_x,H_y,H_z$ 六个分量。本节证明：**已知某个模式的纵向场 $E_z(x,y),H_z(x,y)$，以及频率、传播常数和材料参数，就能用公式算出另外四个横向分量，补全这个模式的电磁场。**
> 本节的最终结果是两条模式场的横向分量与纵向分量的关系式。中间的拆分、叉乘、消元都为得到它们服务。
> 对应 第二章讲义“电磁场和模式场的横向分量与纵向分量的关系”；前置内容见 2.1.3_正规光波导的模式场方程与模式概念。

## 一、先弄清已知什么、要求什么

假设前面的场方程及边界条件已经给出某个模式的传播常数 $\beta$ 和两个纵向场函数 $E_z(x,y),H_z(x,y)$。现在想知道同一个模式的其他四个分量。

| 本节计算需要的已知量                            | 本节要求出的量                      |
| ------------------------------------- | ---------------------------- |
| 两个纵向场函数 $E_z(x,y),H_z(x,y)$           | 两个横向电场分量 $E_x(x,y),E_y(x,y)$ |
| 角频率 $\omega$、传播常数 $\beta$             | 两个横向磁场分量 $H_x(x,y),H_y(x,y)$ |
| 所在位置的绝对电容率 $\varepsilon$，磁导率取 $\mu_0$ | 合起来得到完整的六个场分量                |

**本节的模式场的横向分量与纵向分量的关系式不会单独确定允许的 $\beta$。** $\beta$ 和纵向场函数仍要满足模式场方程、材料界面条件及远处条件；本节负责说明这些量给定后，其他分量怎样随之确定。

也可以按题目所给的主场选择求解顺序。例如第三章平板TE题常先求横向电场 $E_y$，再从Maxwell方程求 $H_x,H_z$。本节提供的是以 $E_z,H_z$ 为起点的通用恢复关系，做题时根据已知场选择方便的路线。

## 二、把六个分量分成横向和纵向

取 $z$ 为波导轴线，$x,y$ 为横截面方向。“纵向”指沿 $z$ 的方向，“横向”指 $x,y$ 所在的平面。因此
$$
\vec E=\underbrace{E_x\hat x+E_y\hat y}_{\vec E_t}
+\underbrace{E_z\hat z}_{\text{纵向电场}},
\qquad
\vec H=\underbrace{H_x\hat x+H_y\hat y}_{\vec H_t}
+\underbrace{H_z\hat z}_{\text{纵向磁场}}.
$$

$\hat x,\hat y,\hat z$ 是三个方向的单位矢量。$E_z$ 是一个标量分量，乘 $\hat z$ 后才成为有方向的矢量；讲义有时直接用粗体 $\boldsymbol E_z$ 表示这个纵向矢量。

例如某点 $\vec E=3\hat x+4\hat y+2\hat z\ \mathrm{V/m}$，则该点 $\vec E_t=3\hat x+4\hat y\ \mathrm{V/m}$、$E_z=2\ \mathrm{V/m}$。这里只是在按方向分组。

下面的 $E_x,E_y,E_z$ 等均表示模式振幅，完整时空场还应乘 $e^{i\beta z-i\omega t}$，实际场取实部。**纵向分量 $E_z(x,y)$ 仍可随横截面位置变化；“纵向”说的是它的方向。** $\vec E_t$ 的下标 $t$ 表示横向，指数中的 $t$ 才表示时间。

横向微分算子
$$
\nabla_t=\hat x\frac{\partial}{\partial x}+\hat y\frac{\partial}{\partial y}
$$
只对横截面位置求导。比如
$$
\nabla_tE_z=\hat x\frac{\partial E_z}{\partial x}+\hat y\frac{\partial E_z}{\partial y}.
$$
完整算子则为 $\nabla=\nabla_t+\hat z\,\partial_z$。它们仍按同样的“横向加纵向”方式拆分。

## 三、先看最终结果：由两个函数算出另外四个函数

取无源、各向同性、非磁性正规波导，时间因子为 $e^{-i\omega t}$。$\varepsilon$ 是绝对电容率，单位 $\mathrm{F/m}$，$\mu_0$ 是真空磁导率，$\omega$ 单位为 $\mathrm{s^{-1}}$。

为缩短公式，记
$$
k_t^2=\omega^2\mu_0\varepsilon-\beta^2=k_0^2n^2-\beta^2,\qquad
k_0=\frac{\omega}{c},\qquad \varepsilon=\varepsilon_0n^2.
$$
$c$ 为真空光速，$\varepsilon_0$ 为真空电容率，$n$ 为本区域的材料折射率。$k_t^2$ 单位为 $\mathrm{m^{-2}}$；它可能为负，符号上的“平方”不代表必须为正。

当 $k_t^2\ne0$ 时，模式场的横向分量与纵向分量的关系式为
$$
\boxed{
\vec E_t=\frac{i}{k_t^2}
\left[-\omega\mu_0\hat z\times\nabla_tH_z+\beta\nabla_tE_z\right]
}
$$
$$
\boxed{
\vec H_t=\frac{i}{k_t^2}
\left[\omega\varepsilon\hat z\times\nabla_tE_z+\beta\nabla_tH_z\right].
}
$$

它们右边只含已知的纵向场及其横向导数，因此可以直接计算左边的横向场。$i^2=-1$，来自本节所用的复数时谐表示。

若矢量式不容易读，可以先把它们展开为四个普通分量公式。利用 $\hat z\times\hat x=\hat y$、$\hat z\times\hat y=-\hat x$，得到
$$
\boxed{
\begin{aligned}
E_x&=\frac{i}{k_t^2}\left(\beta\,\partial_xE_z+\omega\mu_0\,\partial_yH_z\right),\\
E_y&=\frac{i}{k_t^2}\left(\beta\,\partial_yE_z-\omega\mu_0\,\partial_xH_z\right),\\
H_x&=\frac{i}{k_t^2}\left(\beta\,\partial_xH_z-\omega\varepsilon\,\partial_yE_z\right),\\
H_y&=\frac{i}{k_t^2}\left(\beta\,\partial_yH_z+\omega\varepsilon\,\partial_xE_z\right).
\end{aligned}
}
$$

实际代入就是三步：**求 $E_z,H_z$ 对 $x,y$ 的导数 → 算 $k_t^2$ → 代入上述四式。** 不需要在每一道计算题中重新做后面的消元证明。

## 四、例题：由纵向场求出其余四个分量

**题目（教学示例）**：某均匀区域中，已知一个模式的纵向场为
$$
E_z=0,\qquad H_z=H_0\sin(\kappa x),
$$
不随 $y$ 变化。$H_0$ 是磁场振幅，单位 $\mathrm{A/m}$；$\kappa>0$ 是横向波数，单位 $\mathrm{m^{-1}}$。给定 $\omega,\varepsilon,\beta$ 且满足
$$
\kappa^2=\omega^2\mu_0\varepsilon-\beta^2>0.
$$
求其余四个分量。

这里 $k_t^2=\kappa^2$。两个纵向场的横向导数为
$$
\nabla_tE_z=0,\qquad
\nabla_tH_z=\kappa H_0\cos(\kappa x)\hat x.
$$
进一步
$$
\hat z\times\nabla_tH_z
=\kappa H_0\cos(\kappa x)\hat y.
$$

代入横向电场的表达式：
$$
\vec E_t
=-\frac{i\omega\mu_0}{\kappa}H_0\cos(\kappa x)\hat y,
$$
所以
$$
\boxed{E_x=0,\qquad E_y=-\frac{i\omega\mu_0H_0}{\kappa}\cos(\kappa x).}
$$

代入横向磁场的表达式：
$$
\vec H_t
=\frac{i\beta}{\kappa}H_0\cos(\kappa x)\hat x,
$$
所以
$$
\boxed{H_x=\frac{i\beta H_0}{\kappa}\cos(\kappa x),\qquad H_y=0.}
$$

至此，原来只给出的 $E_z,H_z$ 已经补全成六个分量：

| 电场 | 磁场 |
|---|---|
| $E_x=0$ | $H_x=i\beta H_0\cos(\kappa x)/\kappa$ |
| $E_y=-i\omega\mu_0H_0\cos(\kappa x)/\kappa$ | $H_y=0$ |
| $E_z=0$ | $H_z=H_0\sin(\kappa x)$ |

这是TE型场，因为纵向电场恒为零。磁场同时具有横向的 $H_x$ 和纵向的 $H_z$。所有分量还应乘 $e^{i\beta z-i\omega t}$。

本例只给定并恢复了一个均匀区域内的场；若要证明它是某个完整波导允许的模式，还需连接其他材料区域并检查界面条件。完整平板例题见 3-C09_对称平板TE0数值求根与偶对称模场。

## 五、这些公式从哪里来：先拆开Maxwell方程

下面推导第三节的模式场的横向分量与纵向分量的关系式。整个推导始终以 $\vec E_t,\vec H_t$ 为待消去、待求出的横向未知量，以 $E_z,H_z$ 为已知起点。

采用 $e^{-i\omega t}$ 时，$\partial_t\to-i\omega$，Maxwell旋度方程写成
$$
\nabla\times\vec E=i\omega\mu_0\vec H,\qquad
\nabla\times\vec H=-i\omega\varepsilon\vec E.
$$

先看第一条方程的三个普通分量：
$$
\begin{aligned}
\partial_yE_z-\partial_zE_y&=i\omega\mu_0H_x,\\
\partial_zE_x-\partial_xE_z&=i\omega\mu_0H_y,\\
\partial_xE_y-\partial_yE_x&=i\omega\mu_0H_z.
\end{aligned}
$$

把前两行合成一个横向矢量式，第三行单独写成纵向矢量式，就得到两条关系。对磁场同样拆分，共有四条：
$$
\underbrace{\nabla_t\times\vec E_t=i\omega\mu_0H_z\hat z}_{\text{电场旋度方程的纵向部分}},
\tag{1}
$$
$$
\underbrace{\nabla_tE_z\times\hat z+\hat z\times\partial_z\vec E_t
=i\omega\mu_0\vec H_t}_{\text{电场旋度方程的横向部分}},
\tag{2}
$$
$$
\underbrace{\nabla_t\times\vec H_t=-i\omega\varepsilon E_z\hat z}_{\text{磁场旋度方程的纵向部分}},
\tag{3}
$$
$$
\underbrace{\nabla_tH_z\times\hat z+\hat z\times\partial_z\vec H_t
=-i\omega\varepsilon\vec E_t}_{\text{磁场旋度方程的横向部分}}.
\tag{4}
$$

例如式（2）左边的 $x$ 分量正是 $\partial_yE_z-\partial_zE_y$，$y$ 分量正是 $\partial_zE_x-\partial_xE_z$。这说明四条式子只是把两条Maxwell矢量方程按方向重新分组。

**后面的消元主要使用横向关系（2）、（4）。** 纵向关系（1）、（3）仍须满足，可用来检查所得场是否相容。讲义中的 $\nabla_t\times\boldsymbol E_z$ 表示对纵向矢量 $E_z\hat z$ 取旋度，也就是这里的 $\nabla_tE_z\times\hat z$。

## 六、把纵向导数换成 $i\beta$，再联立消元

### 1. 先得到两个便于消元的关系

单个正规模式的所有分量均带 $e^{i\beta z}$，所以
$$
\partial_z[\vec E_t(x,y)e^{i\beta z}]=i\beta\vec E_t(x,y)e^{i\beta z}.
$$
约去公共因子后，式（2）、（4）中的 $\partial_z$ 都变成 $i\beta$。

接下来对式（2）的两边作 $\hat z\times$。这里表示“用 $\hat z$ 从左侧叉乘两边”。对于任意横向矢量 $\vec A_t$，
$$
\hat z\times(\hat z\times\vec A_t)=-\vec A_t,
\qquad
\hat z\times(\vec A_t\times\hat z)=\vec A_t.
$$
例如 $\vec A_t=A_x\hat x+A_y\hat y$，第一次 $\hat z\times$ 将它变成 $-A_y\hat x+A_x\hat y$，再叉乘一次便得到 $-\vec A_t$。

于是式（2）变为
$$
\nabla_tE_z-i\beta\vec E_t=i\omega\mu_0\hat z\times\vec H_t.
$$
移项并用 $1/i=-i$，得到
$$
\boxed{\beta\vec E_t+\omega\mu_0\hat z\times\vec H_t=-i\nabla_tE_z.}
\tag{A}
$$
对式（4）作同样处理，得到
$$
\boxed{\beta\vec H_t-\omega\varepsilon\hat z\times\vec E_t=-i\nabla_tH_z.}
\tag{B}
$$

这时已经没有对 $z$ 的导数。可以把（A）、（B）看成两个联立的线性关系：右边是已知的纵向场导数，左边是要解出的横向场。

### 2. 消去 $\vec H_t$，求 $\vec E_t$

先对（B）两边作 $\hat z\times$：
$$
\beta\hat z\times\vec H_t+\omega\varepsilon\vec E_t
=-i\hat z\times\nabla_tH_z.
$$
由（A）得到
$$
\hat z\times\vec H_t
=\frac{-i\nabla_tE_z-\beta\vec E_t}{\omega\mu_0}.
$$
代入上一式，乘 $\omega\mu_0$：
$$
-i\beta\nabla_tE_z-\beta^2\vec E_t
+\omega^2\mu_0\varepsilon\vec E_t
=-i\omega\mu_0\hat z\times\nabla_tH_z.
$$
将 $\vec E_t$ 的系数合并，得到
$$
(\omega^2\mu_0\varepsilon-\beta^2)\vec E_t
=i[-\omega\mu_0\hat z\times\nabla_tH_z+\beta\nabla_tE_z].
$$
当括号内非零，除以它，就得到第三节的横向电场的表达式。分母来自收集未知量的系数。

### 3. 消去 $\vec E_t$，求 $\vec H_t$

对（A）两边作 $\hat z\times$：
$$
\beta\hat z\times\vec E_t-\omega\mu_0\vec H_t
=-i\hat z\times\nabla_tE_z.
$$
由（B）得到
$$
\hat z\times\vec E_t
=\frac{\beta\vec H_t+i\nabla_tH_z}{\omega\varepsilon}.
$$
代入并乘 $\omega\varepsilon$：
$$
(\beta^2-\omega^2\mu_0\varepsilon)\vec H_t
=-i\omega\varepsilon\hat z\times\nabla_tE_z-i\beta\nabla_tH_z.
$$
两边变号：
$$
(\omega^2\mu_0\varepsilon-\beta^2)\vec H_t
=i[\omega\varepsilon\hat z\times\nabla_tE_z+\beta\nabla_tH_z].
$$
再除以同一个非零系数，就得到横向磁场的表达式。电、磁两式已分别完成消元，不需要靠交换符号猜另一条结果。

## 七、为什么求 $E_z,H_z$ 还能帮助区分模式

| 模式类型 | 纵向场条件 | 恢复其他分量时怎样用 |
|---|---|---|
| TE | $E_z\equiv0$，$H_z$不恒为零 | 所有 $E_z$ 的导数项为零，由 $H_z$ 恢复横向场 |
| TM | $H_z\equiv0$，$E_z$不恒为零 | 所有 $H_z$ 的导数项为零，由 $E_z$ 恢复横向场 |
| 混合模 | $E_z,H_z$都不恒为零 | 两种纵向场的导数项都保留 |
| TEM | $E_z=H_z\equiv0$ | 必须另外检查 $k_t^2=0$ 的例外，不能直接套除法式 |

“恒为零”指整个场函数为零，不能只凭某个节点处 $E_z=0$ 就判断为TE。介质光纤中的HE、EH混合模将在后续章节进一步区分。相关先修内容可联系 7.1.1_导行电磁波的基本假设与场分解、7.1.2_导波分类与纵向场方程、7.2.1_矩形波导中的TM波和TE波场分布。

## 八、使用限制与TEM例外

模式场的横向分量与纵向分量的关系式采用 $e^{i\beta z-i\omega t}$ 约定，适用于 $k_t^2\ne0$ 的位置。分层波导须在每个材料区域取对应的 $\varepsilon$，再用 界面边界条件 连接；不能用一侧的材料参数代表整个波导。若 $k_t^2=0$，应回到未除法的关系（A）、（B）或Maxwell方程处理。

### 正规介质光波导中为什么没有严格TEM束缚模

对应 新版第二章讲义 第 8 页的思考题。这里先限定研究对象：芯层和包层由不同折射率的普通介质组成，没有用两根独立导体提供电压，寻找的是横向受束缚的导模。

**在这种介质光波导中，不存在严格的 TEM 束缚导模。** “正规”只说明结构沿传播方向不变，单凭这个词不能排除 TEM；均匀介质中的同轴传输线也沿传播方向不变，却可以支持 TEM。

#### 1. 为什么不能把两个纵向分量直接置零就结束

若设 $E_z=H_z=0$，模式场的横向分量与纵向分量的关系式的分子为零。在 $k_t^2\ne0$ 时，这确实只能给出零场；但模式场的横向分量与纵向分量的关系式不能用于 $k_t^2=0$，所以还必须回到除法之前的方程检查这一情形。

使用上文未除以 $k_t^2$ 的两条关系，得到

$$
(\omega^2\mu_0\varepsilon-\beta^2)\vec E_t=0,
\qquad
(\omega^2\mu_0\varepsilon-\beta^2)\vec H_t=0.
$$

若某个均匀区域中的 TEM 场不为零，就必须满足

$$
\beta^2=\omega^2\mu_0\varepsilon=k_0^2n^2.
$$

这里 $n$ 是该区域的材料折射率，而 $\beta$ 是整个模式共用的传播常数。不同折射率区域要求不同的 $\beta$，无法让同一非零 TEM 模式在各区同时满足这一关系和界面边界条件。

#### 2. 用平板波导的束缚条件再检查一次

在后续三层介质平板波导中，芯层折射率为 $n_1$，外侧折射率较低。束缚导模在芯层需要横向起伏，在外侧需要横向衰减，因此各区的 $k_t^2=k_0^2n^2-\beta^2$ 一般并不为零。芯层和外侧的场共同接成一个模式，也就不能都取成严格 TEM。

相比之下，均匀介质中传播的平面波可以有 $\beta=k_0n$、$E_z=H_z=0$，但它没有被横向束缚在芯层附近；同轴线的 TEM 则依靠两导体边界维持横向电场。它们的结构与本题的介质芯层—包层不同。

> **重点 · 作答时要交代的条件**

> 
> 对本课程讨论的普通介质折射率导引光波导，严格 TEM 束缚导模不能满足各材料区域及界面的要求。不能仅以“纵向场为零，所以横向场为零”作证明，因为反求横向场的公式在 $k_t^2=0$ 时不能直接使用。后续光纤中的弱导近似场可以近似横向，仍须与严格 TEM 区分。

## 九、读完本节应当能回答的问题

1. 本节的已知量、待求量分别是什么？为什么模式场的横向分量与纵向分量的关系式不能单独求出允许的 $\beta$？
2. 纵向场 $H_z(x,y)$ 可以对横向坐标求导吗？$\nabla_tH_z$ 表示什么？
3. 已知 $E_z=0,H_z=H_0\sin(\kappa x)$，能否用四个分量公式直接恢复其余场？
4. 四条Maxwell拆分式中，哪两条直接用于模式场的横向分量与纵向分量的关系式的消元？
5. 分母 $\omega^2\mu_0\varepsilon-\beta^2$ 是怎样在消元中出现的？何时不能除以它？

学习时先通第一至四节的“给什么、算什么、怎样代入”，再做第五、六节的推导证明。公式及开卷题可对照 第二章_背诵清单、2-D09_推导模式场的横向分量与纵向分量的关系式。
