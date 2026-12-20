# Zhou et al. 2026 — dLLM: Simple Diffusion Language Modeling

- 目录：`data/mineru/G_D1_dLLM_Simple_Diffusion_Language_Modeling`
- 发表处：预印本（原文未标注会议）
- 机构：UC Berkeley、UIUC
- 类型：系统（开源框架，附小模型配方）

## 问题

扩散语言模型的训练、采样、评测组件高度相似，实现却散落在各自的私有代码库，复现与横向比较都困难。Fast-dLLM 一类工具只管推理，评测脚本又各写各的，缺一个把三者统一的框架。

## 方法

训练层给 `MDLMTrainer` 与 `BD3LMTrainer`，二者都包装 HuggingFace `Trainer`，靠 accelerate 支持 FSDP/DeepSpeed、靠 peft 做 LoRA；换扩散目标或从预训练转 SFT，只改 trainer 类或几个参数（图 1）。采样层用 `Sampler(model).sample()` 把模型与解码算法解耦，`MDLMFastdLLMSampler` 可直接替换标准采样器（图 2）。评测层扩展 `lm-evaluation-harness`，逐模型逐任务对齐官方预处理、解码参数与后处理。另附 EditFlow 训练器、终端可视化器，以及把 BERT 式编码器与自回归模型改造成扩散模型的 collator 包装。

## 数据与规模

SFT 用 s1K（LoRA r=128、20 epoch、8×A100）；BERT-Chat 用 Tulu 3 与 SmolTalk；Tiny-A2D 从 Qwen3-0.6B 转出，64×A100。主模型参数量 0.6B–8B，预训练算力未报告。

## 主结果

- LLaDA-Instruct 经 MDLM SFT：GSM8K 79.91→80.59、Countdown 19.92→26.95；LLaDA-Base 的 GSM8K 64.67→73.62，但 HumanEval 25.00→18.90。表 1。
- ModernBERT-large-chat 的 MMLU 29.6、BBH 25.6，高于 GPT-2-medium 的 22.9、17.8，低于 Qwen1.5-0.5B-Chat 的 35.0、18.2。表 2。
- Qwen3-0.6B 转 BD3LM 后 HumanEval 46.3、MBPP 38.2，高于原模型 32.3、36.6；MDLM 变体只有 30.5、29.2。表 3。
- 复现一致性：LLaDA-Base MMLU 65.9 与官方相同，ARC-C 44.1 对 45.9；Dream-Base BBH 63.7 反高于官方 57.9。表 4、表 5。
- 只改一个解码超参就掉点：关 EOS 抑制、cfg_scale=0.5、每步解 4 个 token、temperature=0。图 5。

## 作者承认的局限

未单列 Limitations。正文写明两点：评测只基于标准 benchmark 与官方结果复现，没有用户研究或人工评价；当前核心训练模块只覆盖 MDLM 与 BD3LM，EditFlow 仅为参考实现。

## 可支撑的论点

- 扩散模型的论文分数对解码超参高度敏感，跨论文比较分数而不核对采样配置并不可靠（图 5、表 4）。
- 仅用 SFT 就能把 BERT 或自回归模型转成可用扩散模型，说明扩散能力不必靠从零预训练获得（表 2、表 3）。
- 本文认为，表 1 中 Base 模型在 HumanEval、MBPP 上回退，说明推理式 SFT 数据与代码能力存在冲突。

## 可引用图

- 图 1a（`images/3e7d457bbc0939b2c38e5bae37626931a3752d36787e5233a448f086174882d5.jpg`）：MDLM 预训练的统一 trainer 调用，可与图 1b 的 `images/2d27babe4490a6ad6e57ed6c668a1fe5b42809f3d70c28928eef4da4104c02ad.jpg` 对照。
- 图 2（`images/16171b577d9da9fed2e92ea3579104c9bc966c4a85a18f9a62acf2a788af66b8.jpg`）：采样器热插拔的推理流水线。
- 图 5b（`images/a0293b78804e9e9dd96b02265a3edc940e3ddb0f59456734ad690ae310af9f45.jpg`）：单超参扰动的掉点曲线。

## 关联

应用。它把 LLaDA、Dream 变成可复现基线，也是 d1、Fast-dLLM 类工作共用的实验底座；本文认为其价值在把“能否公平比较”变成工程问题，而非提出新算法。
