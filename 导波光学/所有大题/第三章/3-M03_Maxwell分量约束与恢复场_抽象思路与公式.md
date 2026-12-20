# 3-M03 Maxwell分量约束与恢复场_抽象思路与公式

适用题：证明题给场为TE/TM、恢复其他分量、由旋度推主场方程。详细例题[[3-D03_由Ex为零证明TE并恢复磁场]]、[[3-D05_六个场分量解耦及四条恢复式|3-D05_六个场分量解耦及模式场的横向分量与纵向分量的关系式]]；核对[[第三章_背诵清单]]“新增重点题型”。

## 题面怎样转成可用方程

取$\partial_y=0$、$\partial_z=i\beta$，时谐约定$e^{-i\omega t}$。两条旋度是$\nabla\times\vec E=i\omega\mu_0\vec H$和$\nabla\times\vec H=-i\omega\varepsilon\vec E$。提出传播因子后，场幅均为x的函数。

若给$E_x=0$而允许$E_z$未知，先用$-i\beta H_y=-i\omega\varepsilon E_x$，在β非零时得$H_y=0$；再用$H_y'=-i\omega\varepsilon E_z$，在ωε非零时得$E_z=0$。至此才证明TE，随后求磁场。

## 四条必须就地可用的关系

$$
H_x=-\frac\beta{\omega\mu_0}E_y,\qquad
H_z=-\frac i{\omega\mu_0}E_y',
$$
$$
E_x=\frac\beta{\omega\varepsilon}H_y,\qquad
E_z=\frac i{\omega\varepsilon}H_y'.
$$
ε取各层的绝对介电常数$\varepsilon_0n^2$。TE零分量为$E_x,E_z,H_y$；TM零分量为$H_x,H_z,E_y$。TE仍可有纵向磁场，TM仍可有纵向电场。

若要求主场方程，分别代入剩下的y分量：
$$
-H_z'+i\beta H_x=-i\omega\varepsilon E_y,
\quad -E_z'+i\beta E_x=i\omega\mu_0H_y.
$$
均匀层内得到$F''+(k_0^2n^2-\beta^2)F=0$。每一步说明采用哪条旋度、哪个分量和非零条件，证明链才完整。
