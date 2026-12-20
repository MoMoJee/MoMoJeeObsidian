# Xiong et al. 2025 — Text-guided multi-property molecular optimization with a diffusion language model

- 目录：`data/mineru/Text_guided_multi_property_molecular_optimization_with_a_diffusion_language_model`
- 发表处：Information Fusion 2025, Vol. 127 Part C, 103907
- 机构：武汉大学计算机学院、莆田学院
- 类型：应用（多性质分子优化）

## 问题

主流分子优化靠外部性质预测器在隐空间或化学空间迭代搜索。预测器只在有限数据上训练，误差随迭代累积，把搜索推离最优区域，还容易改动母体骨架。作者把性质要求写进文本描述，用扩散直接学习“源分子→目标分子”。

## 方法

连续扩散语言模型：源与目标 SMILES 分别编码，采样从源分子嵌入而非纯噪声开始；描述由 RECAP 片段、IUPAC 名称和性质变化值按模板拼成，经 SciBERT 编码后由 cross-attention 注入。训练目标是式 6 的去噪损失加 rounding 损失。理论部分把传统方法的误差写成随迭代线性增长（式 8）、方差 $O(Z^2\sigma^2)$（式 12），扩散则每步被系数 $\gamma_t<1$ 衰减（式 9–11），累积方差上界 $O(T\sigma^2)$（式 13）。

## 数据与规模

MMP 数据集 198,558 对源–目标分子及 ADMET 性质，90/10 划分后再从训练部分切 10% 验证；约 181M 参数；训练 $T=2000$、采样 200 步；A6000 上 1.02 秒/分子。

## 主结果

- 表 1：BLEU 0.74（MIMOSA 0.717），Levenshtein 14.838（16.24），FCD 0.109（0.194），Validity 0.993；Exact 仅 0.009。
- 表 2：LogD 0.157（MIMOSA 0.1，作者称 +57%），三项性质全满足比例 0.11（0.075，+46.7%），HV 0.929。
- 表 3、表 4：改用纯噪声起点 BLEU 0.694、Validity 0.895；改用 SMILES 而非 IUPAC 描述 BLEU 0.537、Validity 0.427。
- 图 5：XAC 对 $A_{2A}R$/$A_1R$ 的选择性按预期翻转，对接分数支持该方向；作者注明是训练分布外任务。
- 附录 C：25 个校正 p 值中 24 个小于 0.05，22 个小于 0.001。

## 作者承认的局限

多阶段流水线（RECAP、IUPAC 解析、语言模型嵌入）复杂，依赖外部工具，IUPAC 转换开销大，难以大规模部署；扩散迭代比 GAN、VAE 慢；只验证 ADMET 类性质，向其他性质与更广数据泛化仍是计划。

## 可支撑的论点

- 从源分子嵌入出发采样，能在保持骨架的同时优化性质；改用纯噪声起点后结构指标明显变差（表 3）。
- 描述形式直接影响可控性：IUPAC 名称比 SMILES 字符串带来更高 BLEU 与合法性（表 3）。

## 可引用图

- 图 2（`images/e5fdc73c93e570002580aad83e390f94a4c6c4024bb822813f1cdc324949521e.jpg`）：整体框架。
- 图 1（`images/d7165e90c71df867d92483309563f72d8d1ffc717d3c44934a4a0c49153d2e7a.jpg`）：预测器迭代与文本条件扩散的误差传播对比。
- 图 5（`images/c378fe421a8afb8f6b477be4c7fcdd718665c0d7c4e247b20c6dcfd9714e4f27.jpg`）：XAC 优化前后的对接结果。

## 关联

应用。连续扩散的条件生成路线，与 LLaDA 的离散掩码路线不同，可作“双向条件建模适合结构约束任务”的旁证。
