# Wu et al. 2024 — Self-correcting LLM-controlled Diffusion Models

- 目录：`data/mineru/Self_Correcting_LLM_Controlled_Diffusion_Models`
- 发表处：CVPR 2024
- 机构：加州大学伯克利分校
- 类型：应用（文生图的闭环自我修正）

## 问题

文生图扩散模型对复杂提示仍常出错，尤其是数量、属性绑定、空间关系与否定。现有 LLM 布局方法只在生成前控制，生成仍是开环，无法保证结果符合提示；重训又贵。

## 方法

SLD 把生成改成闭环。给定提示 $P$ 与初始图 $I$，先由 LLM parser 抽取对象、属性与数量 $S$，交给开放词表检测器（OWL-ViT v2）得到当前框 $B_{\mathrm{curr}}$；再由 LLM controller 对照 $P$ 与 $B_{\mathrm{curr}}$，输出修正后的框 $B_{\mathrm{next}}$ 与对象 ID 对应；程序做 diff 得到增加、删除、移动、改属性四类操作。操作在 Stable Diffusion 潜空间执行：删除区重初始化成噪声，新增或修改对象用反演特征合成，重定位在像素空间改框再反演；最后先冻结非编辑区若干步，再全部放开，保证背景一致。循环到 $B_{\mathrm{next}}=B_{\mathrm{curr}}$ 或达到最大轮数。只改 LLM 指令即可转为图像编辑。

## 数据与规模

LMD benchmark，每类 100 条程序提示（否定、数量、属性、空间）。基座为 Stable Diffusion、LMD+、SDXL 与 DALL-E 3；检测器为 OWL-ViT v1/v2；LLM 用 GPT-4。方法免训练，算力未报告。

## 主结果

- LMD 平均：DALL-E 3 从 52.0 升到 78.5（+26.5）；LMD+ 从 79.3 升到 88.3（+9.0）；Stable Diffusion 从 28.5 升到 54.5（+26.0）（表 1、表 2，1 轮）。
- 数量：LMD+ 从 82 升到 98，DALL-E 3 从 38 升到 61（表 1）。
- 空间：DALL-E 3 从 71 升到 83，LMD+ 从 86 升到 92（表 1）。
- 属性收益最小：DALL-E 3 从 74 升到 80，LMD+ 从 49 升到 63（表 1）。

## 作者承认的局限

复杂形状的分割会失败：SAM 删除头发时可能把相邻的脸一起删掉，扩散模型随后无法自然补全（图 8）；需要更好的区域选择。

## 可支撑的论点

- 把生成放进“检测—评估—修正”闭环，可不重训改善数量与空间关系，但属性绑定收益有限（表 1）。
- 本文认为，“迭代修正”需要外部验证器；LLaDA 的并行去噪不等于自我纠错，没有评分信号时，重掩码只是采样启发式。

## 可引用图

- 图 2（`images/047f4f1d3f9018d324c2bf760a78d26c09322ecea58566ba3f685715a08bb43f.jpg`）：SLD 闭环总图。
- 图 3（`images/1d065edbe2aeb0818d3095c906caf85980e7bd0ff7bbe080e479c3c0f513916b.jpg`）：parser 与 controller 的分工、框到操作的转换。
- 图 4（`images/50332270da19f94707d7697f036e48a57b864c6487bc1d872232d821cf514294.jpg`）：潜空间的重初始化与冻结步。

## 关联

应用（视觉生成旁支）。它讨论图像生成的闭环纠错，与 LLaDA 的文本扩散没有直接方法承继，只可类比“生成后验证”。
