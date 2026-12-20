# 【背诵】TE、TM 模的场分量与第三、四章通用关系

> [!important] 背诵范围
> 适用于第三章介质平面波导、第四章金属包层平面波导中讨论的 TE、TM 模。统一取 $x$ 为厚度方向，$z$ 为传播方向，场沿 $y$ 不变，材料各向同性、非磁性，场因子为 $e^{i\beta z-i\omega t}$。
> 基础推导见 [[3.2.1_一般平面波导中模式的种类，平面波导中的TE模与TM模|3.2.1：TE、TM 场分量]]；第四章中的应用见 [[4.3.1_三层结构与模式本征方程#四、两道界面怎样筛选传播常数|4.3：界面条件与本征方程]]。

### 一、【背诵】先记住两组场分量

| 模式  | 一定为零的分量         | 一般可以非零的分量     | 先求的主场    |
| --- | --------------- | ------------- | -------- |
| TE  | $E_x=E_z=H_y=0$ | $E_y,H_x,H_z$ | $E_y(x)$ |
| TM  | $H_x=H_z=E_y=0$ | $H_y,E_x,E_z$ | $H_y(x)$ |

> [!important] 背诵
> ==TE：电场只有 $E_y$，磁场在 $xz$ 面内。==
> ==TM：磁场只有 $H_y$，电场在 $xz$ 面内。==

“一般可以非零”表示这些分量参与模式；在节点等特定位置，某个分量仍可能恰好为零。

**名称的含义**：TE 表示纵向电场 $E_z=0$；TM 表示纵向磁场 $H_z=0$。表中的其余零分量，还用到了这里的一维平面波导条件。

### 二、【背诵】由主场恢复其他场分量的四个公式

#### 1. TE：先求 $E_y(x)$，再求磁场

$$
\boxed{H_x=-\frac{\beta}{\omega\mu_0}E_y},\qquad
\boxed{H_z=-\frac{i}{\omega\mu_0}\frac{dE_y}{dx}}.
$$

#### 2. TM：先求 $H_y(x)$，再求电场

$$
\boxed{E_x=\frac{\beta}{\omega\varepsilon}H_y},\qquad
\boxed{E_z=\frac{i}{\omega\varepsilon}\frac{dH_y}{dx}}.
$$

$\beta$ 是纵向传播常数，$\omega$ 是角频率，$\mu_0$ 是真空磁导率，$\varepsilon$ 是所在层的绝对介电常数，$i^2=-1$。$d/dx$ 表示对厚度坐标求导；上式省略了各分量共有的 $e^{i\beta z-i\omega t}$ 因子。

**分三步记公式**：

1. **看方向**：恢复 $x$ 分量用主场本身乘 $\beta$；恢复 $z$ 分量用主场对 $x$ 的导数乘 $i$。
2. **看分母**：TE 求磁场，分母用 $\omega\mu_0$；TM 求电场，分母用 $\omega\varepsilon$。
3. **看符号**：在本篇相位约定下，TE 两式前面都有负号，TM 两式前面都是正号。

> [!tip] 背诵时连着说
> **TE 电单磁双，TM 磁单电双；横向乘 $\beta$，纵向先求导；TE 带负，TM 带正。**
> “单、双”指本表中参与模式的分量种类数；“横向”在这句口诀中特指恢复出的 $x$ 分量。

### 三、理解依据：为什么只用先求一个主场

当 $\partial/\partial y=0$ 时，麦克斯韦旋度方程分成两组互不耦合的方程：

$$
\mathrm{TE}:\quad(E_y,H_x,H_z),\qquad
\mathrm{TM}:\quad(H_y,E_x,E_z).
$$

可以分别求解这两组。求纯 TE 模时取 TM 组为零；求纯 TM 模时取 TE 组为零，所以就得到第一节的分量表。完整分组过程见 [[3.2.1_一般平面波导中模式的种类，平面波导中的TE模与TM模#二、六个分量分成两组|六个分量如何分成两组]]。

需要检查公式正负号时，回到

$$
\nabla\times\vec E=i\omega\mu_0\vec H,\qquad
\nabla\times\vec H=-i\omega\varepsilon\vec E,
$$

再使用 $\partial/\partial z=i\beta$、$\partial/\partial y=0$ 展开即可。$\vec E,\vec H$ 分别是电场和磁场。

> [!example]- 已有笔记引用：TE：模式场的横向分量与纵向分量的关系式
> ![[3.2.1_一般平面波导中模式的种类，平面波导中的TE模与TM模#三、第一组为什么是 TE 模]]

> [!example]- 已有笔记引用：TM：模式场的横向分量与纵向分量的关系式
> ![[3.2.1_一般平面波导中模式的种类，平面波导中的TE模与TM模#四、第二组为什么是 TM 模]]

#### 【背诵】配合上述场分量关系式使用的两条分量方程

$$
\boxed{-\frac{dH_z}{dx}+i\beta H_x=-i\omega\varepsilon E_y}
\qquad(\mathrm{TE}),
$$

$$
\boxed{-\frac{dE_z}{dx}+i\beta E_x=i\omega\mu_0H_y}
\qquad(\mathrm{TM}).
$$

TE 这条来自 $\nabla\times\vec H=-i\omega\varepsilon\vec E$ 的 $y$ 分量；TM 这条来自 $\nabla\times\vec E=i\omega\mu_0\vec H$ 的 $y$ 分量。再把 $\partial/\partial z$ 换成 $i\beta$，就得到上式。

**用途**：模式场的横向分量与纵向分量的关系式（四条分量式）用于由主场求其余分量；这两条方程用于进一步约束主场的形状。在每个 $\varepsilon$ 为常数的均匀层内，分别代入模式场的横向分量与纵向分量的关系式并消去其余分量，得到

$$
\boxed{E_y''+(\omega^2\mu_0\varepsilon-\beta^2)E_y=0}
\quad(\mathrm{TE}),\qquad
\boxed{H_y''+(\omega^2\mu_0\varepsilon-\beta^2)H_y=0}
\quad(\mathrm{TM}).
$$

撇号表示对 $x$ 求导。普通介质中 $\omega^2\mu_0\varepsilon=k_0^2n^2$，因此两式统一为 $f''+(k_0^2n^2-\beta^2)f=0$，其中 TE 取 $f=E_y$，TM 取 $f=H_y$。

> [!note] 推导示例：TM 怎样消元
> 在均匀层内，将 $E_z=iH_y'/(\omega\varepsilon)$、$E_x=\beta H_y/(\omega\varepsilon)$ 代入上面的 TM 分量方程，得到 $-iH_y''/(\omega\varepsilon)+i\beta^2H_y/(\omega\varepsilon)=i\omega\mu_0H_y$。两边乘 $\omega\varepsilon/i$，再移项，就得到 $H_y''+(\omega^2\mu_0\varepsilon-\beta^2)H_y=0$。

这里简写的二阶波动方程用于均匀层。若 TM 模的 $\varepsilon(x)$ 连续变化，求导时须保留它的变化，原式为 $\frac{d}{dx}(\varepsilon^{-1}H_y')+(\omega^2\mu_0-\beta^2/\varepsilon)H_y=0$。

### 四、【背诵】第三、四章共用时，材料参数怎样代入

| 使用位置 | 场分量与模式场的横向分量与纵向分量的关系式 | 代入材料参数时注意什么 |
|---|---|---|
| 第三章普通介质层 | 使用第一、二节 | $\varepsilon=\varepsilon_0n^2$，$n$ 是该层折射率 |
| 第四章的介质层 | 使用第一、二节 | 代入该介质层的 $\varepsilon$ |
| 第四章的金属层 | 使用第一、二节 | 保留金属 $\varepsilon$ 的符号；有损时使用复介电常数 |

==场分量怎样分组，由这里的平面结构和偏振决定；计算场的具体数值时，要用所在层的材料参数。==

尤其注意，四个公式里的 $\varepsilon$ 是**绝对介电常数**。讲义若给出无量纲的相对介电常数 $\varepsilon_r$，须代入 $\varepsilon=\varepsilon_0\varepsilon_r$。金属区域的负号应保留，不能把 $\varepsilon$ 自动换成 $|\varepsilon|$。

第四章的直接应用可查：

- [[4.2.1_金属介质界面的表面波与传播条件#四、为什么这里能有 TM 表面波，不能有 TE 表面波|4.2：由主场恢复其余分量，并连接界面]]。
- [[4.3.1_三层结构与模式本征方程#四、两道界面怎样筛选传播常数|4.3：TE、TM 的界面连续条件]]。
- [[4.4.2_TE与TM模的传播特征#三、TE 与 TM 的曲线为什么不同|4.4：对称金属包层波导中的 TE、TM 分类]]。

### 五、遮住答案自测

先口述第一节分量表，再默写第二节四个公式，最后回答以下问题。

> [!question]- TM 模的 $H_x$ 为什么为零？
> 本篇的纯 TM 模属于 $(H_y,E_x,E_z)$ 这一组，另一组 $(E_y,H_x,H_z)$ 为零。对束缚模式也可检验：由 $\nabla\cdot\vec H=0$、$\partial/\partial y=0$、$H_z=0$ 得 $dH_x/dx=0$；再用两侧远处场衰减到零，得到 $H_x=0$。

> [!question]- TE 模有没有纵向磁场？TM 模有没有纵向电场？
> TE 一般有 $H_z$，TM 一般有 $E_z$。它们分别由 $E_y$、$H_y$ 对 $x$ 的导数确定。TE 的“横向”限定电场，TM 的“横向”限定磁场。

> [!question]- 已知 $H_y=Ae^{-Px}$，怎样写电场？
> 在该表达式适用的均匀层内，$A$ 为常数振幅，$P$ 为衰减常数。先求导 $dH_y/dx=-PH_y$，得到 $E_x=\beta H_y/(\omega\varepsilon)$、$E_z=-iPH_y/(\omega\varepsilon)$。第二式中的负号来自这次求导。

> [!question]- 换成其他形状的波导，还能直接套分量表吗？
> 先检查结构与坐标。TE 的一般定义是 $E_z=0$，TM 的一般定义是 $H_z=0$；本篇完整分量表还要求场沿 $y$ 不变的一维平面波导条件。适用范围见 [[3.2.1_一般平面波导中模式的种类，平面波导中的TE模与TM模#五、为什么没有一般混合模|平面波导的解耦条件]]。

### 六、【背诵】第三章三层介质波导的 κ、P、q

取三层无损介质 $n_1>n_2\geq n_3$，层号 1、2、3 分别对应芯层、衬底和包层。定义 $k_0=2\pi/\lambda_0$、$N=\beta/k_0$，其中 $\lambda_0$ 是真空波长，$N$ 是有效折射率。

束缚导模的候选范围为

$$
\boxed{k_0n_2<\beta<k_0n_1}
\quad\Longleftrightarrow\quad
\boxed{n_2<N<n_1}.
$$

在这个范围内，三个量均取正实数：

$$
\boxed{\begin{aligned}
\kappa&=\sqrt{k_0^2n_1^2-\beta^2}=k_0\sqrt{n_1^2-N^2},\\
P&=\sqrt{\beta^2-k_0^2n_2^2}=k_0\sqrt{N^2-n_2^2},\\
q&=\sqrt{\beta^2-k_0^2n_3^2}=k_0\sqrt{N^2-n_3^2}.
\end{aligned}}
$$

| 参数 | 对应区域和物理意义 | 主场方程与解的类型 |
|---|---|---|
| $\kappa$ | 芯层横向振荡波数 | $f''+\kappa^2f=0$，正弦、余弦型 |
| $P$ | 衬底向外衰减常数 | $f''-P^2f=0$，选择向外衰减的指数解 |
| $q$ | 包层向外衰减常数 | $f''-q^2f=0$，选择向外衰减的指数解 |

==芯层用“材料波数平方减 $\beta^2$”；两侧衰减用“$\beta^2$ 减材料波数平方”。== 三者单位均为 $\mathrm{m^{-1}}$，TE、TM 都使用这套定义；具体允许的 $\beta$ 还须满足各自的本征值方程。

**与第四章的区别**：第四章可用 $k_0^2\varepsilon_{jr}$ 替换 $k_0^2n_j^2$，但“芯层振荡、三个量均为正实数”须重新判断。表面型模式的芯层可改用 $\gamma=\sqrt{\beta^2-k_0^2\varepsilon_{1r}}>0$，此时 $\kappa=i\gamma$；有损时两侧衰减参数也可能为复数，应选向外衰减的根。层号随各节结构确定。

定义来源见 [[3.1_2_往返相位与射线法本征值方程#二、三个横向参数|三个横向参数]]；结合全反射和相位自洽条件使用，见 [[习题 3.1#二、第一条条件：上下界面同时全反射|习题 3.1 的束缚条件]]。阶段复习入口：[[第三章_背诵清单]]。
