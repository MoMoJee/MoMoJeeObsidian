# 2-M04 横纵场消元与TEM存在性证明方法

**用途**：考场先匹配题干，再用本页公式及步骤。完整代表题与计算例见下列编号；偏门的孤立推导2-D18已将方法与题解合在一篇。

**公式关联**：[[第二章_背诵清单]]。

## 识别题目

已知纵向场求横向场，用旋度分解再消元；问TEM是否存在，回到除法以前的方程。

## 抽象步骤与公式

记 $\vec E=\vec E_t+E_z\hat z$、$\vec H=\vec H_t+H_z\hat z$，传播因子 $e^{i\beta z}$。横向方程可整理为
$$
\beta\vec E_t+\omega\mu_0\hat z\times\vec H_t=-i\nabla_tE_z,
$$
$$
\beta\vec H_t-\omega\varepsilon\hat z\times\vec E_t=-i\nabla_tH_z.
$$
对其中一式作 $\hat z\times$，利用 $\hat z\times(\hat z\times\vec A_t)=-\vec A_t$，再用另一式消去横向未知量，得到
$$
(k_0^2n^2-\beta^2)\vec E_t=i[-\omega\mu_0\hat z\times\nabla_tH_z+\beta\nabla_tE_z],
$$
$$
(k_0^2n^2-\beta^2)\vec H_t=i[\omega\varepsilon\hat z\times\nabla_tE_z+\beta\nabla_tH_z].
$$
当 $k_t^2=k_0^2n^2-\beta^2\ne0$，除以它即可恢复横向场。

TEM设 $E_z=H_z=0$ 时，应使用这两条未除法式。非零场要求当地 $\beta^2=k_0^2n^2$。普通不同折射率芯层—包层共用一个β，不能在各区满足相同TEM要求和界面连接，因此没有严格TEM束缚导模。“正规”只限制纵向结构，同轴线可正规且有TEM。

**单题例外**：2-D10的存在性反证就是本类偏门分支，完整方法与证明已合在该题；不再要求额外背一套结论。

## 本方法对应的题目

- [[2-D09_由纵向场推导横向场恢复公式|2-D09 推导模式场的横向分量与纵向分量的关系式]]（P1）
- [[2-D10_证明普通介质芯包波导无严格TEM束缚模|2-D10 证明普通介质芯包波导无严格TEM束缚模]]（P2）
