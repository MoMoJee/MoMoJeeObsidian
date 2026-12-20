# Yao et al. 2026 — TimeROME-DLM: Temporal Causal Tracing and Low-Rank Inference-Time Knowledge Editing for Masked Diffusion Language Models

- 目录：`data/mineru/Yao_2026_TimeROME_DLM_Temporal_Causal_Tracing_and_Low_Rank_Inference_Time_Knowledge_Editin`
- 发表处：原文未标注会议信息（IEEE 双栏模板）
- 机构：南加州大学、北京大学、史蒂文斯理工学院、多伦多大学
- 类型：应用（知识编辑 / 遗忘）

## 问题

ROME、MEMIT、AlphaEdit 等定位-编辑方法都建立在自回归的从左到右前向上，把事实钉在某个早期 MLP 坐标；掩码扩散的提交顺序依赖数据，这个位置热点不存在。作者复现后发现：把 AR 坐标的编辑搬过来，要么把 retain 集打崩几百 nat，要么完全无效；梯度类方法（NPO、SimNPO、RMU、GA/GD）在原学习率下直接把模型打散，降低学习率又几乎不动 forget 集。

## 方法

沿去噪轨迹而不是 token 位置做因果追踪。对每个事实跑三次扩散：干净轨迹记录各层、各步、各模块的残差；损坏轨迹给 subject token 的嵌入加高斯噪声；补丁轨迹在单个坐标 $(\ell,k,m)$ 把干净残差贴回。以“补丁后后续步目标 token 对数概率的回升”定义 Temporal Indirect Effect，并按 $e^{-\tau(k'-k)}$ 在时间上加权（式 3–4），在 8 条验证事实上取平均效应最大的坐标（式 5）。编辑写成闭式低秩残差：把全部事实的 subject key 堆成 $U$、目标差堆成 $D$，解一次岭回归 $G=(UU^\top+\lambda I)^{-1}$（式 11），每个去噪步在所有位置执行 $h\leftarrow h+\alpha\,\mathrm{TopQ}_q(D^\top G U h)$（式 12），只保留幅值最大的 $q$ 条事实。主干冻结，只调 $\alpha,\lambda,q$ 三个超参。

## 数据与规模

六个骨干：LLaDA-8B-Base/Instruct、Dream-7B-Instruct、MMaDA-8B、DiffuLLaMA-7B、LLaDA-MoE-A1.4B，均用 LoRA $r=128$、$e=10$ 在 TOFU 上微调。数据：TOFU forget01/05/10（40/200/400 条），RWKU，MUSE-Books/News，WHP，WMDP-Bio，lm-evaluation-harness 12 项。542 次运行，4×A100-80GB，共约 48 GPU 小时；每格 2–5 个种子，2000 次 bootstrap 置信区间与配对 t 检验。

## 主结果

- 表 I（TOFU forget01，LLaDA-8B-Base，$\alpha=2,q=4$）：ForgetLP −118.94，对照 no_edit −35.70，$\Delta_{\mathrm{fLP}}=-83.24$ nat（$p<10^{-4}$）；最强梯度基线 AlphaEdit 只有 −11.9，MEMIT −3.3。
- 表 II（跨骨干）：同一组超参得 $\Delta_{\mathrm{fLP}}$ 分别为 −83.2、−41.0、−84.8、−91.4、−73.2、−49.7 nat，六个骨干的 KS $p$ 都降到 0.14–0.21。
- 表 III（规模）：$\lvert F\rvert$ 从 1 增到 400，安装时间 6.4 s→56.1 s（事实数 400×，时间 9×）；闭式求解 3.87 s，端到端约 26 s。
- 表 V（流式）：顺序插入 50 条事实，RetainLP 稳态波动 ≤0.5 nat，RealAuth 在 ~2 nat 内；ForgetLP 单调下降。
- 成本：0 额外显存，对比梯度方法 35–51 GB 激活显存与 17–54 s 训练（第 IV-D 节）。

## 作者承认的局限

原文列 5 条：TOFU forget05 上 $\lvert F\rvert=200$、$\alpha=1$ 会把 ForgetTR 推到 RetainTR 之上，KS $p$ 方向反了；RWKU 上 $\beta$ 惩罚无法区分目标事实与同 subject 邻居，两者都掉约 25 nat；上下文重学习攻击下编辑减弱约 8 nat；全局只选一个坐标，未做逐事实选择；Dream-7B 未记住 TOFU，基线 KS $p$ 已是 0.72，只能当压力测试。

## 可支撑的论点

- 掩码扩散的事实定位带时间轴：LLaDA-8B-Base 的间接效应集中在第 8–19 层残差流、8 步中的第 1–2 步，而不是某个固定 token 位置（图 2）。
- 本文认为，−83 nat 的幅度已超出“编辑”范畴，更接近定向遗忘；把它当作知识编辑的成功案例引用时要说明目标是压低 forget 集概率，不是改写为另一个答案（目标文本默认 "I don't know."）。

## 可引用图

- 图 1（`images/8098adb91031f120e299c5df422268dcf4bf328a1586c27c94ec185373f8ceff.jpg`）：追踪→选坐标→低秩编辑记忆→每个去噪步挂钩的完整流程。
- 图 2（`images/87d242d1984c7c458884d1f30fcf56f2a4cbf45b7c049213972b94b514cc7f06.jpg` 及 `images/8af4d10ee18baad0021bfe4f4d637eeb8e795cc299140df2132ca31101dc8fd8.jpg`、`images/1186e4fb486f41fe77bf1947ba81b5378219a8b74d9be13df6a723f15ccb2f16.jpg`、`images/9fa04d4d8d32b5e63d57ea8f9c1723a5a056db490f75070db9424c8bfe2aeb4c.jpg`）：层×去噪步的 TIE 热图，残差流有明显热带的，注意流与 MLP 单独贡献小。

## 关联

应用。它把 LLaDA 当作可分析的白盒对象，证明“沿去噪轨迹做因果干预”可行；主线关系上是 LLaDA 生态的安全侧延伸，与 d1、LLaDA 1.5 的对齐工作互补。
