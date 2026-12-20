# 4-D04 Drude电导率与复介电率的完整推导

| 项目 | 内容 |
| --- | --- |
| 编号 | 4-D04 |
| 优先级 | P1 |
| 相近题型可能性 | 高，依据材料推断 |
| 零级题类 | 推导证明 |
| 一级方向与知识点 | 金属材料响应：光频电导率与实虚部 |
| 二级方法 | 时谐特解代入并有理化复分母 |
| 方法编号 | 4-M02 |
| 来源 | [[习题 4.2]]原问“简述金属相对电容率的特性和等离子体表面波的特点”；新版讲义第8页；旧模拟12。原简述改为证明型，SPW部分续见4-D05、4-D06。 |

**优先级依据**：作业4.2已标背诵，讲义完整教授，能自然考查模型、复数代数和近似三个层次。

## 题干

自由电子满足 $\dot v+\gamma_dv=-(e/m_e)E_0e^{-i\omega t}$。推导光频电导率 $\sigma(\omega)$ 与复相对介电率的三种等价写法；拆出实、虚部，给出负实部的精确条件及 $\gamma_d/\omega\ll1$ 的近似。说明何时才可把材料响应近似为 $1$，并解释虚部符号。

## 详细解答

### 1. 求电子周期速度与电流

$-e$ 为电子电荷、$m_e$ 为质量、$N_e$ 为数密度；$\gamma_d>0$ 为阻尼率。对给定角频率 $\omega>0$，长期周期解设为 $v=v_\omega e^{-i\omega t}$。代入运动方程并约去公共因子：
$$
(\gamma_d-i\omega)v_\omega=-\frac e{m_e}E_0,
\qquad v_\omega=-\frac{eE_0}{m_e(\gamma_d-i\omega)}.
$$
由 $J_\omega=-N_e e v_\omega=\sigma E_0$，得
$$\boxed{\sigma(\omega)=\frac{N_e e^2}{m_e(\gamma_d-i\omega)}}.$$
暂态为 $Ce^{-\gamma_dt}$，随时间消失；持续驱动产生的周期解仍然保留。$\omega=0$ 时回到直流 $\sigma_0=N_e e^2/(m_e\gamma_d)$。

### 2. 把电流装进有效介电率

本章背景电位移为 $\varepsilon_0E$，电子贡献显式写在 $J$ 中。磁场旋度式为
$$
\nabla\times\vec H=(\sigma-i\omega\varepsilon_0)\vec E
=-i\omega\varepsilon_0\left(1+\frac{i\sigma}{\varepsilon_0\omega}\right)\vec E.
$$
因此 $\widetilde\varepsilon_r=1+i\sigma/(\varepsilon_0\omega)$。定义 $\omega_p^2=N_e e^2/(m_e\varepsilon_0)$，利用 $\gamma_d-i\omega=-i(\omega+i\gamma_d)$：
$$
\boxed{\widetilde\varepsilon_r=1+\frac{i\sigma}{\varepsilon_0\omega}
=1-\frac{\omega_p^2}{\omega(\omega+i\gamma_d)}}.
$$
采用有效介电率后，磁场旋度式已包含同一自由电子电流；再额外加 $\sigma E$ 会重复计数。

### 3. 不作近似地分离实虚部

分式乘分母共轭：
$$
\frac1{\omega+i\gamma_d}
=\frac{\omega-i\gamma_d}{\omega^2+\gamma_d^2}.
$$
所以
$$
\boxed{\widetilde\varepsilon_r
=1-\frac{\omega_p^2}{\omega^2+\gamma_d^2}
+i\frac{\omega_p^2\gamma_d}{\omega(\omega^2+\gamma_d^2)}}.
$$
这是第三种等价写法。实部小于零等价于
$$\boxed{\omega^2+\gamma_d^2<\omega_p^2}.$$
采用 $e^{-i\omega t}$ 时 $\operatorname{Im}\widetilde\varepsilon_r>0$ 对应被动吸收，源于电子碰撞耗散。

### 4. 光频近似与适用性

当 $\gamma_d/\omega\ll1$，分母中的 $\gamma_d^2$ 为二阶小量，得到
$$
\boxed{\varepsilon'\approx1-(\omega_p/\omega)^2,\qquad
\varepsilon''\approx(\gamma_d/\omega)(\omega_p/\omega)^2}.
$$
虚部分子的首阶 $\gamma_d$ 必须保留，才能描述最低阶吸收。仅有 $\omega>\omega_p$ 不足以令介电率接近 $1$，还需 $\omega\gg\omega_p$，使 $\omega_p^2/\omega^2\ll1$。是否可先忽略损耗，还应算 $|\varepsilon''/\varepsilon'|$；实部接近零时这个比值可以很大。

该模型材料参数随频率变化，故有色散。原作业4.2的表面波场分布、TM存在及慢波性质，分别由4-D05、4-D06的边界推导补齐。

公式对照：[[第四章_背诵清单]]；本页直接保留所需公式。
