# Khastagir et al. 2024 — LLM Meets Diffusion: A Hybrid Framework for Crystal Material Generation

- 目录：`data/mineru/LLM_Meets_Diffusion_A_Hybrid_Framework_for_Crystal_Material_Generation`
- 发表处：NeurIPS（正文含 NeurIPS Paper Checklist，年份未在文本中标注）
- 机构：印度理工学院克勒格布尔分校；印韩科学技术中心（班加罗尔）
- 类型：方法（晶体材料生成）

## 问题

晶体生成要同时给出离散原子类型与连续坐标、晶格。LLM 擅长原子类型，组分有效性高，但有限精度编码使坐标与晶格不准；等变去噪模型结构有效性接近满分，却常把原子种类配错，组分有效性低。

## 方法

两模块独立训练。LLM 侧用 LLaMA-2-7B 加 LoRA，在 CIF 文本序列上微调；数值按固定精度序列化（分数坐标 2 位小数、晶格长度 1 位、角度取整），原子类型作离散 token。扩散侧沿用 DiffCSP 的等变 GNN：坐标在分数空间用 wrapped normal 加噪、score matching 学习（式 1），晶格用 DDPM（式 2），损失为两项之和。采样先让 LLM 生成 $(\hat A,\hat X,\hat L)$，保留 $\hat A$ 作最终组分，把 $\hat X,\hat L$ 在中间步 $\tau$ 注入扩散、从 $\tau$ 去噪到 0；$\tau$ 按数据集在验证集上选。

## 数据与规模

MP-20 与 Perov-5，60/20/20 划分；LLM 为 7B；扩散规模与算力未报告。稳定性对每个模型生成 10000 个结构，用 CHGNet 松弛后与 Materials Project 凸包比较，$E_{hull}<0$ 为稳定、$<0.1$ eV/atom 为亚稳。

## 主结果

- 表 2，MP-20：结构有效性 99.94、组分 93.55、COV-P 99.84、COV-R 98.52；DiffCSP 为 100/83.25/99.76/99.71，LLaMA-2 为 97.70/93.55/99.32/96.95。
- 表 2，Perov-5：100/98.92/98.82/99.31；DiffCSP 为 100/98.85/98.27/99.74。
- 表 3，MP-20：亚稳率 62.02%、MSUN 35.94%、稳定率 16.79%、SUN 9.21%；DiffCSP 为 35.04/32.19/7.36/5.61，LLaMA-2 为 56.60/26.66/12.67/4.84。
- 5.3 节：空间群匹配率比 LLM 基线高 42%；三档原子数的组分匹配与 LLM 相当（图 2b）。

## 作者承认的局限

LLM 与扩散模型之间没有交互，两者独立训练、单向传递；当前只用了 LLaMA-2-7B 与扩展 DiffCSP 的普通扩散。

## 可支撑的论点

- 离散组分交 LLM、连续几何交等变扩散，可同时拿到高结构有效性与高组分有效性（表 2）。
- 稳定性提升来自“固定 LLM 组分、只让扩散修结构”的分工，不是单模型变强（表 3、图 2a）。
- 本文认为，这里的扩散是 E(3) 等变几何扩散（连续变量），与 LLaDA 的离散掩码只共享名称，不能作文本扩散的证据。

## 可引用图

- 图 1（`images/448a3c1c8b4ca80a1120f9198095bef3d93fe4446ce580fb9cd5d0c17395d649.jpg`）：LLM 生成中间表示、保留原子类型、扩散修坐标与晶格的单向流程。
- 图 2a（`images/f84ae5c25caf7ae8929cc5fa77c16ff09e8c8c9dd141d8d243b63a92a97570bb.jpg`）：松弛后 $E_{hull}$ 分布直方图，说明“更多低能结构”而非仅平均值。

## 关联

同名同源不同域。可作“LLM 管离散、扩散管连续”的跨域案例，但方法不继承 LLaDA，也不评测文本生成，属主体文献之外的扩展应用。
