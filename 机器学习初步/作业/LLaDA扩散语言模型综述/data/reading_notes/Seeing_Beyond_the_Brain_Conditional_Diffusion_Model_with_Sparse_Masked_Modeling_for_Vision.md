# Chen et al. 2023 — Seeing Beyond the Brain: Conditional Diffusion Model with Sparse Masked Modeling for Vision Decoding

- 目录：`data/mineru/Seeing_Beyond_the_Brain_Conditional_Diffusion_Model_with_Sparse_Masked_Modeling_for_Vision`
- 发表处：CVPR 2023
- 机构：新加坡国立大学、香港中文大学、斯坦福大学
- 类型：应用（fMRI 视觉解码）

## 问题

从 fMRI 重建看到的图像很难：配对样本少，个体脑区差异大，体素维度又远低于像素。此前方法用有限配对数据直接回归图像特征，结果模糊、语义弱。作者要用大规模无配对 fMRI 自监督预训练加条件扩散，在少量配对上重建语义正确的图像。

## 方法

两阶段。Stage A 把体素切成 patch，随机 mask 75%，用 1D 卷积编码到 1024 维，维度远大于 patch，形成过完备、带局部性的稀疏表示，对应视觉皮层稀疏编码；解码器只重建被 mask 的 patch，预训练后丢弃。Stage B 把 fMRI 潜变量接到 LDM：一路投影成 cross-attention 的 K/V，一路加到时间步嵌入，构成 double conditioning；只微调 fMRI 编码器、cross-attention 头与投影头，LDM 其余冻结。目标是式 2 的去噪 MSE，生成 256×256、250 步 PLMS。

## 数据与规模

预训练用 HCP 与 GOD，共 136,000 段 fMRI、340 小时。GOD 有 1,250 张图、200 类，1,200 训练、50 测试且类不重叠。BOLD5000 有 5,254 对、113 张测试。编码器接近 ViT-Large：patch 16、1024 维、24 层，fMRI 编码器 303M 可训练参数；预训练与微调各 500 epoch；算力未报告。

## 主结果

- GOD 上 100-way top-1 为 0.212，比 Ozcelik 等方法相对提升 66%；50-way top-1 为 0.274，提升 39%（图 6，1000 试次，Subject 3）。
- FID 1.67，对比方法最好为 2.36 或更高（5.1 节）。
- 同一 fMRI 五次随机采样：50-way 0.2385±0.030，100-way 0.1736±0.029，FID 2.22±0.3（5.1 节）。
- 消融：完整 23.9%，去掉 SC-MBM 的同架构编码器 2.6%、小编码器 3.4%；只用 cross-attention 15.6%；只微调编码器 13.7%（表 1、表 2，50-way top-1，五次平均）。
- BOLD5000 四名被试的 50-way top-1 为 19%–34%（图 8）。

## 作者承认的局限

缺少强像素级引导与可解释分析，像素级表现受限；只做视觉皮层、单被试解码，未做跨被试泛化，也未纳入其他脑区。

## 可支撑的论点

- 大规模 mask 建模的 fMRI 表示可在很少配对上支撑条件扩散重建，语义分类提升远大于像素相似度（表 1、图 6）。
- 本文认为，这是“masked modeling + conditional diffusion”的视觉应用，不能当作 LLaDA 语言建模的证据。

## 可引用图

- 图 2（`images/233c11dbf62af260d6f03f14c517496e48002a9dce73e021e52a79ea15206036.jpg` 等 5 张：`images/c4a54f5d42632d9c7d9496ed0e0557d1e274264182438068fcbd3b9fb9cba92e`、`images/20f6273b9abfe8b79c7b5d84b41371eda15228db848595a3e191a931fb537d3d`、`images/fa76bd73328b9a64991948e4edfdf4cfa9dacb6f5e90955b08d4f295ab5d130d`、`images/9ccb2c8244b32cfcf15e14698a00738a5896121326ee0a9190cd35c88c90d5c0`）：五名被试的视觉区掩码，说明个体差异。
- 图 3（`images/73c50460304ac63b8ec52d76c04a8ca98a79d1c62547d6c264f407a96cb435a6.jpg`）：SC-MBM 预训练与 DC-LDM 双条件微调的两阶段总图。

## 关联

应用（跨模态旁支）。它把掩码建模与条件扩散结合在神经解码上，与 LLaDA 主线没有直接承继。
