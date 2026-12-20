# Pei et al. 2025 — LEAF: Large Language Diffusion Model for Time Series Forecasting

- 目录：`data/mineru/Pei_2025_LEAF_Large_Language_Diffusion_Model_for_Time_Series_Forecasting`
- 发表处：Findings of EMNLP 2025，pp. 1076–1091
- 机构：东北大学软件学院、对外经济贸易大学、北京大学、Terminus Group、威斯康星大学麦迪逊分校
- 类型：应用（零样本时间序列预测）

## 问题

把 LLM 用于时序预测的做法多把数值对齐到文本空间，再自回归地逐个输出未来值。作者认为这种分解不适合时序：季节、趋势、周期是整段未来共享的全局结构，逐 token 预测难以捕获；而且每一步依赖前一步，误差会累积，序列内部一致性会变差。他们要改用整段并行去噪的扩散语言模型。

## 方法

先把数值序列按数字级 token 化，并用百分位重标定：减去 $\beta$ 分位数作偏移，再除以 $\alpha$ 分位数，避免大数值产生过长 token 串。把历史 $X_{1:L}$ 与全掩码的未来 $X_{L+1:L+H}$ 拼接后送入预训练 LLaDA-Base，一次预测所有掩码位置，再按预测置信度重掩最低的 $s/t$ 比例，迭代到全部生成，最后反缩放。默认块长为目标 token 数的 1.2 倍，去噪步数为块长的一半（约每步 2 个 token），CFG 权重 2.5；不加额外 prompt，也不做任务微调。

## 数据与规模

直接使用公开的 LLaDA-base 8B 权重，无训练。评测三组：Darts 8 个单变量序列（AirPassengers、AusBeer、MonthlyMilk、Sunspots、Wine、Wooly、GasRateCO2、HeartRate）；Monash 过滤后 14 个数据集；Informer 的 4 个 ETT 数据集 × 预测长度 96/192。全部实验在单张 A100 80GB 上完成；训练 token、算力未报告。

## 主结果

- 表 1（Darts，MSAE 以 naive 为 1）：LEAF 的算术平均 0.67，LLMTime 0.68、TimesFM 0.68、监督 ARIMA 0.60；几何平均 0.50，LLMTime 0.53、TimesFM 0.58、PatchTST 0.64。AirPassengers MAE 23.01（LLMTime 34.37、TimesFM 62.51），MonthlyMilk 8.00（12.53）。
- 表 3（Informer，平均 MAE）：LEAF 0.37，零样本 PatchTST 0.35、TimesFM 0.36、LLMTime 0.45；ETTm1 h=96 为 0.17，是表中最好。
- 表 2（Monash）表现不稳：nn5 daily 5.56，TimesFM 3.54；bitcoin 1.18e18，TimesFM 1.3e18。
- 表 4（Darts 消融）：去掉重标定，AM 从 0.67 升到 0.84；去掉偏移 0.88；去掉 CFG 0.91；改成半自回归后 AirPassengers 从 23.01 升到 57.77。
- 图 4（AirPassengers 去噪顺序）：分隔符先被确定，再定高位数字，最后细化低位。

## 作者承认的局限

数字级 token 化对高精度或大数值可能失效，影响细粒度精度；在部分数据集上仍落后于最强监督方法；迭代去噪使推理更慢。作者把高精度处理与效率列为后续工作。

## 可支撑的论点

- 不做任何任务微调，直接把 LLaDA 的掩码扩散采样用于时序，就能在 Darts 的几何平均 MSAE 上做到 0.50，优于 LLMTime 0.53 与 TimesFM 0.58（表 1）。
- 整段并行去噪比半自回归更稳：改成半自回归后 AirPassengers MAE 从 23.01 升到 57.77（表 4）。
- 本文认为，这是“LLaDA 可当通用序列去噪器”的应用证据，不是语言能力证据；表 1/3 中含作者复现的基线，且 Monash 上优势不稳定，写作时不宜只说“全面超过”。

## 可引用图

- 图 1（`images/2e3983cf2535281b365a8f1cf0ec92e1ee525c3c9775cf5203c4fb52c082eea8.jpg`）：历史序列、掩码预测段与迭代去噪的整体流程。
- 图 4（`images/e4fc7053dcaa3e58cd7d10be5167af0638364ca681588021e8c43adb22622a65.jpg`）：AirPassengers 上每个数字 token 的去噪次序，可说明“先结构、后高位、再低位”。

## 关联

应用。把 LLaDA 原样迁到零样本时序预测，属于主线的跨任务外推；它依赖 LLaDA 的掩码目标与低置信度重掩码，不改变模型本身。
