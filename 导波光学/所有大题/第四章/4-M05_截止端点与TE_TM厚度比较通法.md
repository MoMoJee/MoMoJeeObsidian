# 4-M05 截止端点与TE_TM厚度比较通法

**适用题型**：单侧金属的衬底截止、双侧金属的 $N=0$端点、截止厚度差与简并。详细证明4-D08、4-D11；数值例题4-C08、4-C09、4-C10。

**第一步只做结构判断**。有普通介质衬底，取 $N=\sqrt{\varepsilon_2}$、$P=0$；两侧均为金属时，讲义普通分支端点取 $N=0$。$N=\sqrt{\varepsilon_1}$是芯层场型转换，不能在这类题中误代。

单侧金属 $\varepsilon_3=-M$：令
$$K=k_0\sqrt{\varepsilon_1-\varepsilon_2},\qquad R=\sqrt{\frac{\varepsilon_2+M}{\varepsilon_1-\varepsilon_2}}.$$
代入本征式后
$$\boxed{w_{c,m}^{\rm TE}=\frac{m\pi+\arctan R}{K},\quad
w_{c,m}^{\rm TM}=\frac{m\pi-\arctan[(\varepsilon_1/M)R]}{K}}.$$
同阶相减时 $m\pi$消掉，剩两个正角之和，故TE截止厚度较大。$m=0$的TM形式负值不代表负物理厚度，要单独追踪TM0表面支。

双侧相同金属：令 $r=\sqrt{M/\varepsilon_1}$，直接代 $N=0$，再用 $\arctan r+\arctan(1/r)=\pi/2$：
$$\boxed{w_{c,m}^{\rm TE}=\frac{m\pi+2\arctan r}{k_0\sqrt{\varepsilon_1}},\quad
w_{c,m}^{\rm TM}=\frac{(m-1)\pi+2\arctan r}{k_0\sqrt{\varepsilon_1}}}.$$
因此 $w_{c,m}^{\rm TM}=w_{c,m-1}^{\rm TE}$（$m\ge1$）。截止简并不表示一般厚度的传播常数相同。对有折返的TM1，端点不自动等于整支最低厚度。

反正切需用弧度与 $m\pi$相加；结果中 $1/k_0$给出长度单位。改变波长时若金属有色散，应重算该波长的 $M$，不能固定材料参数却称为精确扫频结果。

公式来源与对照：[[第四章_背诵清单]]。
