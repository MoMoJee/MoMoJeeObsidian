# Zhang et al. 2025 — Flexible-length Text Infilling for Discrete Diffusion Models

- 目录：`data/mineru/Flexible_length_Text_Infilling_for_Discrete_Diffusion_Models`
- 发表处：预印本（原文未标注会议，致谢提到匿名审稿人）
- 机构：Virginia Tech 计算机系
- 类型：方法（离散扩散的变长文本填充）

## 问题

离散扩散生成时 token 位置固定，只能原位把掩码还原成词。做文本填充必须预先知道被填片段的位置与长度；真实长度一旦与掩码区不同，模型无法把 token 挪走，没有 oracle 位置就生成不出正确样本。

## 方法

DDOT 同时去噪 token 值与连续位置。序列分 prompt、response、pad：prompt 全程钳住，response 加噪，pad 只占位。位置在 $[-1,1]$ 上线性插值 $z_t=(1-t)z_0+tz_T$（式 4），真值位置按真实长度均匀铺开（式 3）。关键是样本级最优传输耦合：prompt 集内一一匹配（式 6），非 prompt 池里对 response 做单射匹配（式 7），多余槽位变 pad。集内轨迹不交叉、顺序保持，prompt 与 response 之间仍可交叉，从而允许片段移动伸缩。位置损失是到直线路径的速度 MSE（式 9），与 SEDD 的 score entropy 损失相加。

## 数据与规模

骨干为 SEDD 的 DiT，加位置头与类型嵌入，先在 FineWeb-Edu 10B token 子集微调，再在 One-Billion-Word、Yelp、CodeParrot 微调。small 90M、medium 320M 非嵌入参数；48×L40、80×A30 或 8×A100。

## 主结果

- One-Billion-Word-Block：DDOT-U BLEU-2/4 63.7/58.4、成功率 100；LC 为 55.1/47.9、54.7，PoP 为 59.2/50.0、58.6。表 2。
- Yelp-Block 64.9/59.5、SR 100；CodeParrot-Block 53.7/51.0，但 SR 仅 10.8，低于 LC 的 16.9。表 2。
- 1–6 个随机关键词：DDOT-U 在 One-Billion-Word 16.3/5.2、Yelp 21.2/7.9，低于 AutoTemplate-base 的 18.3/7.6 与 23.7/10.8，但 SR 100。表 3。
- 去掉 OT（small，One-Billion-Word）：BLEU-2 从 15.7 掉到 13.2，NIST-2 从 3.2 掉到 1.60。表 4。
- 16 步推理每批：DDOT-U 3.03 秒、BLEU-2 63.1；PoP 3.13 秒、59.4。表 5。

## 作者承认的局限

Limitations 三条：扩散骨干仍落后自回归骨干，微调模型间的对比也如此；扩散模型不能像自回归那样用 KV cache 存历史激活；继承大规模文本模型的常见风险。

## 可支撑的论点

- 位置也可扩散；把位置与 token 值联合去噪，是掩码扩散从“填空”走向“变长编辑”的必要一步（图 1、表 2）。
- 顺序约束不必靠后处理，训练时的集内 OT 耦合即可保证不交换 prompt 词序，成功率从 54.7 提到 100（表 2、表 4）。
- 本文认为，表 3 说明收益集中在长 prompt 与块状填充，1–6 个随机关键词时仍不如自回归模板方法。

## 可引用图

- 图 1（`images/72c2bb052fc4a1c671e59cff0eab04a64dd7057e1c77883825876675912d29f5.jpg`）：掩码 token 被移到 “brown” 右侧，直观说明位置可动。
- 图 2（`images/0fc91b31f6603829ed4bd1d32ee479c38e4a3490824c843e62e90f022786739b.jpg`）：prompt/response 两组各自 OT 耦合与双头预测。
- 图 4b（`images/9716252c73aba38be7d60386a2af78df8ce3b1aecae78bcaaa1fe80b8817697c.jpg`）：有 OT 时轨迹接近直线，可与无 OT 的 `images/bd7b098a01d68079ee1a2385eafee57bc7b772c7ffe0d32da8ac77b1fe8da1eb.jpg` 对照。

## 关联

扩展。它给掩码扩散补上变长、变位置的能力，与 EOS/变长控制类工作同属生成接口的扩展。
