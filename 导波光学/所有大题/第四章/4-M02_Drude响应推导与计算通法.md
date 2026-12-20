# 4-M02 Drude响应推导与计算通法

**适用题型**：电子运动推光频电导率、三种介电率表达、近似和数值比较。详细例题4-D04、4-C01；同法变式4-C02。

**识题与步骤**：给阻尼率 $\gamma_d$、电子密度 $N_e$或等离子体频率 $\omega_p$，首先分清它们与光频率 $\omega$、模式传播常数 $\beta$。

1. 运动方程 $\dot v+\gamma_dv=-(e/m_e)E_0e^{-i\omega t}$，设周期特解 $v_\omega e^{-i\omega t}$；暂态 $Ce^{-\gamma_dt}$不决定长期响应。
2. 求出 $v_\omega$后，使用电子负电荷 $J_\omega=-N_e e v_\omega$，与 $J_\omega=\sigma E_0$比较。
3. 代入有效介电率，再乘分母共轭分离实虚部：
$$\boxed{\sigma=\frac{N_e e^2}{m_e(\gamma_d-i\omega)},\quad
\omega_p^2=\frac{N_e e^2}{m_e\varepsilon_0},\quad
\widetilde\varepsilon_r=1+\frac{i\sigma}{\varepsilon_0\omega}=1-\frac{\omega_p^2}{\omega(\omega+i\gamma_d)}}.$$
$$\boxed{\varepsilon'=1-\frac{\omega_p^2}{\omega^2+\gamma_d^2},\qquad
\varepsilon''=\frac{\omega_p^2\gamma_d}{\omega(\omega^2+\gamma_d^2)}}.$$
4. 数值题先算 $g=\gamma_d/\omega$、$Q=(\omega_p/\omega)^2$，再用 $\varepsilon'=1-Q/(1+g^2)$、$\varepsilon''=Qg/(1+g^2)$，减少数量级错误。
5. 负实部严格判据为 $\omega^2+\gamma_d^2<\omega_p^2$；无损束缚近似还应检查 $|\varepsilon''/\varepsilon'|\ll1$。

当 $g\ll1$，取 $\varepsilon'\approx1-Q$、$\varepsilon''\approx Qg$。保留虚部首阶；$\omega>\omega_p$并不等价于 $\widetilde\varepsilon_r\approx1$，后者需要远高于 $\omega_p$。角频率转真空波长用 $\lambda_0=2\pi c/\omega$。

公式来源与对照：[[第四章_背诵清单]]。
