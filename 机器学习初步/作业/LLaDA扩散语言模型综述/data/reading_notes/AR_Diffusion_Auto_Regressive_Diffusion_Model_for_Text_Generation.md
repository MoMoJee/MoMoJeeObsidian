# Wu et al. 2023 — AR-Diffusion: Auto-Regressive Diffusion Model for Text Generation

- 目录：`data/mineru/AR_Diffusion_Auto_Regressive_Diffusion_Model_for_Text_Generation`
- 发表处：NeurIPS 2023
- 机构：清华大学深圳国际研究生院、复旦大学、微软亚洲研究院、Microsoft Azure AI、Microsoft、苏州大学、IDEA Research
- 类型：方法（文本扩散生成）

## 问题

文本扩散通常每步并行预测所有 token，位置依赖被削弱，质量低于从左到右的自回归模型；自回归质量好却要逐 token 解码，步数随长度增长。作者要把“左侧先确定、右侧依赖左侧”的顺序性放进扩散时间步。

## 方法

提出多级扩散。句子级仍随机采一个时间步 $t$，范围扩展到 $[0,N+T]$；token 级用线性函数 $f(n,t)$ 给每个位置分配自己的扩散时间，锚点取 $(n_e,t_e)=(2N,T)$，越靠左的 token 移动速度越快，越早去噪完成。前向按位置独立加噪，反向也按位置分解计算。推理时加入 skipping：从 $T+N$ 到 0 均匀取 $M$ 个句子级时间点，每个 token 在相邻点之间跨过更大的时间区间，从而用远少于 $T+N$ 的步数完成采样。最后用 MBR 从多条候选里选一条。

## 数据与规模

Transformer-base 架构。XSUM、CNN/DailyMail、IWSLT14 De→En 与 En→De、COMMONGEN。训练用 2000 个扩散步，推理默认 20 步。8 张 Tesla V100-32G，XSUM 与 CNN/DM 约 20 小时，IWSLT14 约 5 小时。参数量未报告。

## 主结果

- 表 2，XSUM：$k=500$ 时 ROUGE-1/2/L 为 32.2/10.6/25.2，Transformer 为 30.5/10.4/24.2，GENIE 为 29.3/8.3/21.9；$k=50$ 为 31.7/10.1/24.7。
- 表 3，CNN/DailyMail：$k=500$ 为 40.2/17.1/37.7，Transformer 为 39.5/16.7/36.7；$k=50$ 为 39.6/16.3/37.1。
- 表 4，IWSLT14 De→En：$k=1$、20 步的 BLEU 为 30.19，SeqDiffuSeq 用 2000 步为 29.83；$k=50$ 为 34.95，GENIE 为 30.08；$k=500$ 为 35.62。
- 表 7，XSUM 只给 2 步时平均 ROUGE 下降 1.34，GENIE 下降 4.20；给 3 步时本方法下降 0.64，GENIE 下降 2.81。作者据此称相对 GENIE 最多快 600×。

## 作者承认的局限

最优结果需要大量候选样本。表 3 中 $k=50$ 的 ROUGE-2 比 $k=500$ 低 0.8，作者把更高效的采样列为后续工作。

## 可支撑的论点

- 文本扩散可以通过位置相关的时间步安排获得从左到右的生成顺序，并在摘要与翻译上接近或超过同规模自回归 Transformer（表 2、表 4）。
- 本文认为，100×–600× 的加速对象是 SeqDiffuSeq、GENIE 这类需上千步或大量候选的扩散基线；20 步推理仍有 20 次前向，不能与 LLaDA 的单步并行解码直接比较。

## 可引用图

- 图 1(a)（`images/6f7182ff3d3688be764854cc2d0baffb587b3321d6e582feeb00c5b0b0eaa0dd.jpg`）：Diffusion-LM 所有 token 共享时间步的二维示意。
- 图 1(b)（`images/3fd7fb9aac9ec0fb6ec88b4da23c293c80db81bea734d911aecc104c1208fdd0.jpg`）：从扩散视角看自回归，已解码 token 停在 $t=0$，待解码 token 在 $t=T$。
- 图 1(c)（`images/a0994c25cf577f61156c6035508ad59576b41af37a42f9f5e04843081f9be7f1.jpg`）：AR-Diffusion 的位置相关时间步与锚点，直接画出动态移动速度。

## 关联

前史。它用序列顺序改造连续文本扩散，与 LLaDA 的全并行掩码扩散构成方法上的对照。
