# 4-C06 SPW传播常数波长穿透深度与棱镜角

| 项目 | 内容 |
| --- | --- |
| 编号 | 4-C06 |
| 优先级 | P1 |
| 相近题型可能性 | 高，依据材料推断 |
| 零级题类 | 计算题 |
| 一级方向与知识点 | 单界面SPW：完整模式参数与激发 |
| 二级方法 | 色散式算N再恢复横向衰减参数 |
| 方法编号 | 4-M03、4-M08 |
| 来源 | [[第四章_模拟题]]第18题，教学自拟综合数值题；方法来自新版讲义第10—13页。 |

**优先级依据**：SPW原证明最自然的综合计算变式，覆盖题目常见的波数、波长、尾场与耦合四个小问。

## 题干

无损介质 $\varepsilon_d=2.25$、金属 $\varepsilon_m=-18.0$、真空波长 $\lambda_0=0.800\,\mu\mathrm m$。求 $N,\beta,\lambda_{\rm SPW},v_p/c$ 以及两侧场幅穿透深度；棱镜 $n_p=2.00$ 时求匹配内角，并证明从该介质直接照射为何不能匹配。

## 详细解答

### 1. 判断存在并统一长度单位

$-18<-2.25$，满足 $\varepsilon_m<-\varepsilon_d$。以下长度都用 $\mu\mathrm m$，所以
$$k_0=2\pi/\lambda_0=7.853982\,\mu\mathrm m^{-1}.$$
不能一部分横向波数用 $\mathrm{m^{-1}}$、另一部分仍以微米代入。

### 2. 求沿界面的模式参数

$$N=\sqrt{\frac{\varepsilon_d\varepsilon_m}{\varepsilon_d+\varepsilon_m}}
=\sqrt{\frac{-40.5}{-15.75}}=1.603567.$$
于是
$$\boxed{\beta=k_0N=12.59439\,\mu\mathrm m^{-1}},$$
$$\boxed{\lambda_{\rm SPW}=\lambda_0/N=0.498888\,\mu\mathrm m},\qquad
\boxed{v_p/c=1/N=0.623610}.$$
$N$无单位。$\beta$管沿面相位；下一步的两个衰减常数管离开界面的方向。

### 3. 求两侧场幅穿透深度

两侧主磁场分别为 $Ae^{-\alpha_dx}$ 和 $Ae^{\alpha_mx}$，其中
$$\alpha_d=k_0\sqrt{N^2-\varepsilon_d},\qquad
\alpha_m=k_0\sqrt{N^2-\varepsilon_m}.$$
场幅降至界面值 $1/e$ 的距离为 $\delta_j=1/\alpha_j$，故
$$\boxed{\delta_d=0.224578\,\mu\mathrm m},\qquad
\boxed{\delta_m=0.0280723\,\mu\mathrm m}.$$
若题目问强度降至 $1/e$，结果须再除2；强度与场幅平方成正比。

### 4. 棱镜角与直接入射的限制

$$\sin\theta_p=N/n_p=1.603567/2,\qquad
\boxed{\theta_p=53.3008^\circ}.$$
角度从棱镜底面法线量起。介质直接入射时 $k_\parallel\le k_0\sqrt{2.25}=1.50k_0$，小于 $\beta=1.603567k_0$，所以不能匹配。TM偏振和空间场重叠仍需同时满足；本页计算不代替薄膜实际共振的精确多层求解。

公式对照：[[第四章_背诵清单]]；本页直接列出所需公式。
