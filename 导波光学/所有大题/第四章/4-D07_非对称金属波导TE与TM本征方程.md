# 4-D07 非对称金属波导TE与TM本征方程

| 项目 | 内容 |
| --- | --- |
| 编号 | 4-D07 |
| 优先级 | P1 |
| 相近题型可能性 | 高，依据材料推断 |
| 零级题类 | 推导证明 |
| 一级方向与知识点 | 非对称金属波导：分区场和界面系数 |
| 二级方法 | 分区解用对数导数消去振幅 |
| 方法编号 | 4-M04 |
| 来源 | 新版讲义第16页；[[4.3.1_三层结构与模式本征方程]]；作业4.3的前置推导、旧模拟14。 |

**优先级依据**：本征式与界面系数均已标背诵，是4.3截止比较和TM0极限的共同起点。

## 题干

三层结构为介质衬底 $x<0$、介质芯层 $0<x<w$ 和金属包层 $x>w$。相对介电率满足 $\varepsilon_1>\varepsilon_2>0$、$\varepsilon_3=-M<0$，采用无损非磁性模型。由分区场和界面条件推导普通芯层导模的 TE、TM 本征方程，并解释界面系数的符号。

## 详细解答

取传播因子 $e^{i\beta z-i\omega t}$，真空波数 $k_0=\omega/c$，定义
$$\kappa^2=k_0^2\varepsilon_1-\beta^2,\quad P^2=\beta^2-k_0^2\varepsilon_2,\quad q^2=\beta^2+k_0^2M.$$
普通束缚场要求 $\kappa,P,q>0$，即 $\sqrt{\varepsilon_2}<N=\beta/k_0<\sqrt{\varepsilon_1}$。取主场 $F=E_y$（TE）或 $F=H_y$（TM），各层方程分别允许正弦和指数解。舍去远处发散项：
$$
F=\begin{cases}Be^{Px},&x<0,\\A\cos(\kappa x-\phi),&0<x<w,\\Ce^{-q(x-w)},&x>w.\end{cases}
$$
$A,B,C$ 是振幅；$\phi$ 是芯层场在下界面的横向相位。所有横向波数单位为 $\mathrm{m^{-1}}$，$w$ 为全厚度。

TE连续 $F,F'$；TM连续 $F,F'/\varepsilon$，后者来自
$$E_z=\frac{iH_y'}{\omega\varepsilon_0\varepsilon_r}.$$
用界面系数 $c_{12},c_{13}$ 统一表示：TE均为1；TM分别 $\varepsilon_1/\varepsilon_2$、$\varepsilon_1/\varepsilon_3$。

在 $x=0$，场连续得 $B=A\cos\phi$。导数条件对TE是 $A\kappa\sin\phi=PB$，对TM是
$$\frac{A\kappa\sin\phi}{\varepsilon_1}=\frac{PB}{\varepsilon_2}.$$
两种情况统一为
$$\tan\phi=c_{12}\frac P\kappa.$$
在 $x=w$，场连续得 $C=A\cos(\kappa w-\phi)$。相应导数条件消去 $C$ 后为
$$\tan(\kappa w-\phi)=c_{13}\frac q\kappa.$$
反解正切时保留整数分支，将两角相加，得到
$$
\boxed{\kappa w=m\pi+\arctan(c_{12}P/\kappa)+\arctan(c_{13}q/\kappa)}.
$$
其中
$$\boxed{c_{12}=c_{13}=1\ ({\rm TE});\quad c_{12}=\varepsilon_1/\varepsilon_2>0,\ c_{13}=-\varepsilon_1/M<0\ ({\rm TM}).}$$
负系数只出现在TM金属界面，源于电容率加权导数。它使TE和TM上界面相位项分处零的两侧。$m\pi$用于记录分支，不能仅用正切式而漏掉模阶。

若 $N>\sqrt{\varepsilon_1}$，芯层 $\kappa$ 为虚数，应改写指数或双曲场；这里实数反正切推导的场型假设已改变，须回到边界条件继续求解。

公式对照：[[第四章_背诵清单]]；本页直接保留所需公式。
