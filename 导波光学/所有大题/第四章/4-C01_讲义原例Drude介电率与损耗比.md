# 4-C01 讲义原例Drude介电率与损耗比

| 项目 | 内容 |
| --- | --- |
| 编号 | 4-C01 |
| 优先级 | P1 |
| 相近题型可能性 | 高，依据材料推断 |
| 零级题类 | 计算题 |
| 一级方向与知识点 | 金属材料响应：介电率数值 |
| 二级方法 | 精确式代入并检查近似 |
| 方法编号 | 4-M02 |
| 来源 | 新版讲义第8页原例；[[4.1.3_交变电场下的电导率与介电响应#七、把讲义的例子完整算一遍]]。 |

**优先级依据**：讲义带数值的原例，材料实虚部又是作业4.2背诵重点。

## 题干

给定 $\omega_p=10^{16}\,\mathrm{s^{-1}}$、电子阻尼率 $\gamma_d=10^{14}\,\mathrm{s^{-1}}$，照射角频率 $\omega=1.2\times10^{15}\,\mathrm{s^{-1}}$。求复相对介电率的实部、虚部和 $|\varepsilon''/\varepsilon'|$，比较光频近似，并求对应真空波长。

## 详细解答

采用 $e^{-i\omega t}$，Drude精确公式为
$$\varepsilon'=1-\frac{\omega_p^2}{\omega^2+\gamma_d^2},\quad
\varepsilon''=\frac{\omega_p^2\gamma_d}{\omega(\omega^2+\gamma_d^2)}.$$
这里相对介电率无单位，$\omega_p$为材料等离子体角频率，$\gamma_d$是电子速度阻尼率。

先算公共分母：
$$\omega^2+\gamma_d^2=1.44\times10^{30}+0.01\times10^{30}=1.45\times10^{30}\,\mathrm{s^{-2}}.$$
代入得
$$\varepsilon'=1-\frac{10^{32}}{1.45\times10^{30}}=-67.9655,$$
$$\varepsilon''=\frac{10^{32}\times10^{14}}{1.2\times10^{15}\times1.45\times10^{30}}=5.74713.$$
所以
$$\boxed{\widetilde\varepsilon_r=-67.9655+5.74713i},\qquad
\boxed{|\varepsilon''/\varepsilon'|=0.08456\approx1/12}.$$
负实部且虚部约为实部绝对值的8.46%，可以先用实部研究无损束缚结构；要求真实传播损耗时仍需保留虚部。

$\gamma_d/\omega=1/12\approx0.08333$。光频近似为
$$\varepsilon'\approx1-(\omega_p/\omega)^2=-68.4444,$$
$$\varepsilon''\approx(\gamma_d/\omega)(\omega_p/\omega)^2=5.78704.$$
它们接近精确值。近似只略去分母的二阶阻尼，保留虚部的一阶阻尼。

由 $\lambda_0=2\pi c/\omega$，取 $c=3.00\times10^8\,\mathrm{m/s}$：
$$\boxed{\lambda_0=1.5708\,\mu\mathrm m}.$$
讲义将波长写为约 $1.55\,\mu\mathrm m$，是相近的示例数值；严格以题给角频率换算得到本答案。

公式对照：[[第四章_背诵清单]]；本页直接列出所需公式。
