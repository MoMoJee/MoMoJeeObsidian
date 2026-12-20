# Nguyen et al. 2025 — OmniCast: A Masked Latent Diffusion Model for Weather Forecasting Across Time Scales

- 目录：`data/mineru/OmniCast_A_Masked_Latent_Diffusion_Model_for_Weather_Forecasting_Across_Time_Scales`
- 发表处：NeurIPS 2025（arXiv:2510.18707）
- 机构：UCLA、UC Irvine、Argonne National Laboratory、Allen Institute for AI
- 类型：应用（掩码潜空间扩散用于气象预报）

## 问题

数据驱动天气预报在 1–15 天已能超过业务 IFS，但延伸到 2–6 周的次季节到季节（S2S）尺度就失效。主流做法按 6 小时或 12 小时逐步自回归滚动，误差会累积；多步微调要反传很多次前向，算力上不可行。短间隔训练还只学到初始条件问题，学不到 S2S 更依赖的边界条件。

## 方法

两阶段。先用连续 VAE 把 69×H×W 的气象场压成 h×w 个 D 维 latent token，S2S 设置为 1024×8×16、空间压缩 16 倍。再在 latent 序列上做掩码生成：把初始条件 token 与未来 token 拼接，随机掩掉未来 token，双向 Transformer（MAE 式 encoder-decoder，16 层、1024 维、16 头）输出每个位置的 $z_i$，每个被掩位置再接一个小型 diffusion MLP head 建模连续分布。另加只作用于前 10 帧的指数降权 MSE，帮助短期确定性。推理从全掩码开始，按 cosine schedule 每步随机选一部分位置去噪，最后用 VAE decoder 回到气象场。

## 数据与规模

ERA5 的 69 个变量（4 个地面变量 + 5 个高空变量 × 13 个气压层）。S2S 用 1.40625°（128×256），1979–2020 训练、2021 验证、2022 测试，00UTC 初始场；中期用 0.25°（721×1440），1979–2018 训练、2019 验证、2020 测试。S2S 一次生成 T=44 帧、24 小时间隔，含初始帧共 5760 个 latent token，集合成员 50；训练 4 天、32×A100，VAE 训 200 epoch、主模型训 100 epoch。

## 主结果

- 图 4（S2S，1–44 天，T850/Z500/Q700）：前 10 天 RMSE、SSIM 略差于对比方法，第 10 天后追上 ECMWF-ENS，成为表现最好的两类方法之一；偏差接近 0，作者称为所有基线中最低。
- 图 5：谱散度与谱残差两项物理一致性指标明显好于其他深度学习模型，部分变量上优于所有基线。
- 图 6（CRPS、SSR）：与 ECMWF-ENS 一起处于前两名；短 lead 落后，第 15 天后反超。
- 图 7（中期，12 小时间隔）：与 IFS-ENS 相当，略逊 Gencast。
- 图 8 与 5.3 节：15 天预报在 0.25° 下 29 秒（A100），Gencast 为 480 秒（TPUv5）；1.0° 下 11 秒对 224 秒；摘要称整体快 10–20 倍。

## 作者承认的局限

未单列 Limitations。正文承认：短 lead 的 RMSE/SSIM 略差，因为训练目标是整段未来而不是短期最优；中期概率预报略逊 Gencast；VAE 重建质量构成预报上限，latent 维度到 1024 后不再增加，以免 diffusion 训练困难（B.1）；Fuxi-S2S 因预测日均值而不可比，Gencast、NeuralGCM 因算力无法在 S2S 上跑。

## 可支撑的论点

- 把整段未来 latent 一起做掩码生成，可以避开自回归滚动的误差累积：在 44 天 S2S 上，OmniCast 第 15 天后在 CRPS 上超过 ECMWF-ENS（图 6）。
- 同一套模型不改结构就能覆盖中期与 S2S，且推理比 Gencast 快一个量级（图 8）。
- 本文认为，这不是 LLaDA 的语言建模扩展，而是“掩码生成 + 连续 token 扩散头”在气象场的迁移；结果主要是曲线比较，正文没有一张汇总数值表，引用时应写“图 4–6 的曲线趋势”，不要编造具体 RMSE。

## 可引用图

- 图 1（`images/c59d31ada9d4bee3b31141d7ef039bd2e5700e90bac533d65ce8807324b14558.jpg`）：初始条件 token 与被掩未来 token 一起进 Transformer，输出逐位置 $z_i$。
- 图 4（`images/6afe77a055e8e12f5625d95945341cb37b10b64dfbd178d4c98ebfb61e572b7d.jpg`）：1–44 天确定性指标曲线。
- 图 6（`images/de70c0b9e56ab2841c74de489d10ab8f9cfa21fb81f53ec6bfd282ddbede48f0.jpg`）：CRPS 与 SSR 的概率预报曲线。

## 关联

应用/扩展（非语言）。它复用了 LLaDA 所属的“随机掩码 + 双向去噪”生成框架，但对象是连续气象 latent，不是文本 token；可作为扩散范式跨模态外推的旁证，不能算 LLaDA 主线的方法改进。
