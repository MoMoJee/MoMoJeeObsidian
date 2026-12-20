# 2-D14 由边界条件推导TE与TM菲涅耳系数

| 编号 | 优先级 | 相近题型可能性 | 零级题类 | 一级方向与知识点 | 二级方法 | 方法编号 |
|---|---|---|---|---|---|---|
| 2-D14 | P1 | 高（推断） | 推导证明 | 界面光学／TE与TM反射振幅 | 切向场连续建立二元线性方程 | 2-M06 |

**来源与题目性质**：讲义2.2菲涅耳公式；[[2.2_反射折射与菲涅耳公式_推导二]]。正式推导整理，重点用于后续反射相移和第三章本征方程。

**优先级依据**：两份推导笔记明确展开，界面法直接贯穿后续本征值题，题型复用高。

**公式关联**：[[第二章_背诵清单]]。采用 $e^{i\beta z-i\omega t}$，$k_0=\omega/c=2\pi/\lambda_0$。下文重列所需公式。

## 题干
在两个无损非磁性介质的平面界面，从切向场连续推导TE和TM的振幅反射系数。TE按 $E_r/E_i$ 定义，TM按讲义的 $H_r/H_i$ 定义。解释为何正入射时两系数相差负号而功率反射率相等。

## 完整解答

### 一、推导前先固定约定

界面取为 $x=0$，入射面为 $xOz$，时间因子取 $e^{-i\omega t}$。反射、折射定律已经给出
独立阅读时先看符号：$x$ 是法向、$z$ 是沿面方向，$\hat{\vec y}$ 是垂直入射面的单位矢量；$n_1,n_2$ 分别为入射侧和透射侧折射率。$\theta_1,\theta_r,\theta_2$ 为从法线量起的入射、反射、透射角。$\vec E,\vec H$ 是电磁场复振幅，$E_0,H_0$ 不带撇为入射，单撇为反射、双撇为透射；这些撇号不是求导。$\omega$ 是角频率、$t$ 是时间，$i^2=-1$；$\vec k$ 是波矢，$\mu_0$ 是真空磁导率，$\varepsilon$ 是所在材料的电容率。$\eta_j=\eta_0/n_j$ 是第 $j$ 种材料的波阻抗，$\eta_0=\sqrt{\mu_0/\varepsilon_0}$，$\varepsilon_0$ 为真空电容率，$j=1,2$。

$$
\theta_r=\theta_1,
\qquad
n_1\sin\theta_1=n_2\sin\theta_2.
$$

讲义对两种偏振采用不同场量定义反射系数：

- TE 波用电场振幅 $r_{\mathrm{TE}}=E_0'/E_0$；
- TM 波用磁场振幅 $r_{\mathrm{TM}}=H_0'/H_0$。

比较公式时必须先确认这个定义，否则 TM 反射系数可能相差一个负号。

### 二、TE 波：电场垂直于入射面

取三列波的电场均沿 $y$ 方向：

$$
\vec E_i=\hat{\vec y}E_0,
\quad
\vec E_r=\hat{\vec y}E_0',
\quad
\vec E_t=\hat{\vec y}E_0''.
$$

平面波中

$$
\vec H=\frac{1}{\omega\mu_0}\vec k\times\vec E.
$$

因此三列波在界面上的切向磁场分量为

$$
H_{iz}=\frac{n_1}{\eta_0}E_0\cos\theta_1,
$$

$$
H_{rz}=-\frac{n_1}{\eta_0}E_0'\cos\theta_1,
$$

$$
H_{tz}=\frac{n_2}{\eta_0}E_0''\cos\theta_2.
$$

反射项的负号来自反射波波矢法向分量的反向。切向 $E_y$、$H_z$ 连续，给出

$$
E_0+E_0'=E_0'',
$$

$$
n_1\cos\theta_1(E_0-E_0')
=n_2\cos\theta_2E_0''.
$$

令 $r_{\mathrm{TE}}=E_0'/E_0$，消去透射振幅，得到
消元具体是：第一式除以 $E_0$ 得 $E_0''/E_0=1+r$；代入第二式得到 $a(1-r)=b(1+r)$，其中 $a=n_1\cos\theta_1$、$b=n_2\cos\theta_2$。展开后 $a-b=(a+b)r$，再除以 $a+b$ 就是下式。TM 的消元相同，只需改用 $a=\eta_1\cos\theta_1$、$b=\eta_2\cos\theta_2$。

$$
\boxed{
r_{\mathrm{TE}}=
\frac{n_1\cos\theta_1-n_2\cos\theta_2}
{n_1\cos\theta_1+n_2\cos\theta_2}
}.
$$

斯涅耳定律给出

$$
n_2\cos\theta_2
=\sqrt{n_2^2-n_1^2\sin^2\theta_1},
$$

所以讲义把 TE 反射系数写成

$$
r_{\mathrm{TE}}=
\frac{n_1\cos\theta_1-
\sqrt{n_2^2-n_1^2\sin^2\theta_1}}
{n_1\cos\theta_1+
\sqrt{n_2^2-n_1^2\sin^2\theta_1}}.
$$

### 三、TM 波：磁场垂直于入射面

为与讲义一致，取

$$
\vec H_i=\hat{\vec y}H_0,
\quad
\vec H_r=\hat{\vec y}H_0',
\quad
\vec H_t=\hat{\vec y}H_0''.
$$

平面波中

$$
\vec E=-\frac{1}{\omega\varepsilon}\vec k\times\vec H.
$$

三列波在界面上的切向电场分量为

$$
E_{iz}=-\eta_1H_0\cos\theta_1,
$$

$$
E_{rz}=+\eta_1H_0'\cos\theta_1,
$$

$$
E_{tz}=-\eta_2H_0''\cos\theta_2.
$$

切向 $H_y$、$E_z$ 连续：

$$
H_0+H_0'=H_0'',
$$

$$
\eta_1\cos\theta_1(H_0-H_0')
=\eta_2\cos\theta_2H_0''.
$$

令 $r_{\mathrm{TM}}=H_0'/H_0$，再用 $\eta_j=\eta_0/n_j$ 消去透射振幅：

$$
r_{\mathrm{TM}}=
\frac{n_2\cos\theta_1-n_1\cos\theta_2}
{n_2\cos\theta_1+n_1\cos\theta_2}.
$$

代入 $n_2\cos\theta_2$ 的根式，得到讲义形式

$$
\boxed{
r_{\mathrm{TM}}=
\frac{n_2^2\cos\theta_1-
n_1\sqrt{n_2^2-n_1^2\sin^2\theta_1}}
{n_2^2\cos\theta_1+
n_1\sqrt{n_2^2-n_1^2\sin^2\theta_1}}
}.
$$

### 四、用正入射检查符号

令 $\theta_1=0$：

$$
r_{\mathrm{TE}}=\frac{n_1-n_2}{n_1+n_2},
\qquad
r_{\mathrm{TM}}=\frac{n_2-n_1}{n_2+n_1}.
$$

因此在讲义的场量定义下

$$
r_{\mathrm{TE}}=-r_{\mathrm{TM}}.
$$

这不表示正入射时两种偏振有不同反射率。两种定义使用的场量方向不同，而功率反射率均为

$$
R=|r|^2.
$$
$r$ 是振幅比，可以带相位；$R$ 是反射功率占入射功率的比例。$|r|$ 是复数模；两者不能相混。例如 $r=-0.2$ 时，电场反相且幅度为入射的五分之一，而反射功率为 $R=0.04$。

> **结论**：菲涅耳振幅系数由切向电场、磁场连续共同决定。讲义的 TE 系数以电场振幅定义，TM 系数以磁场振幅定义，正入射时二者因此相差一个负号。
