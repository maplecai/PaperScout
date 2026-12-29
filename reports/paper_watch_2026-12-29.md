# Paper Scout 日报 2026-12-29

共推荐 **4** 篇论文。

## 1. Extending the Receptive Field of Genomic Foundation Models through Positional Adaptation and Sparse Pretraining

bioRxiv · 预印本 · 2026-12-28 · 相关性 9/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接研究预训练基因组基础模型的位置编码处理（YaRN/DRoPE推理期位置适配、SparsePT稀疏预训练），与我评估GFM输入/位置处理策略（padding）如何影响模型性能的active project属同一核心问题。
- **任务与验证范围**：输入→输出：短上下文预训练的基因组基础模型 + 位置编码调整或稀疏预训练策略 → 在 32K–1M token 长上下文下于长程调控基准任务上的性能（核心是上下文长度扩展能力，而非新的序列到功能预测任务）。物种/细胞体系：摘要未说明（仅称标准基因组基准）。验证范围：覆盖 32K–1M token 多档上下文长度与多个监督式长上下文下游任务；是否跨细胞类型：摘要未说明。
- **核心方法**：以位置编码为中心的低成本上下文扩展范式：推理期旋转位置编码频率重标定（YaRN）、校准后移除位置编码（DRoPE），以及新提出的 SparsePT——保留真实基因组坐标、采样有序不连续窗口的稀疏继续预训练。
- **主要发现与证据**：事后位置扩展使短上下文训练的模型在 32K–1M token 上匹配原生长上下文模型；低预算扩展方法在监督式长上下文任务上一致优于 GFM 基线；但 YaRN、DRoPE、SparsePT 三者无单一最优，性能权衡随下游任务而异。摘要未给出具体数值指标与基线模型名称。
- **可借鉴点（研究建议）**：可借鉴其「位置编码是低成本干预杠杆」的视角：推测 padding 引起的性能退化可能部分是位置分布外效应，可设计位置重标定/移除的对照实验加以检验——此为对本人研究的推测性建议，论文本身未涉及 padding。
- **迁移边界**：原论文任务是 GFM 上下文长度扩展与长程调控交互基准，与我的增强子活性预测/虚拟表观特征/padding 评估属不同任务；其「匹配原生长上下文模型」的结论仅在其基准上成立，跨任务迁移未经证明；SparsePT 依赖真实基因组坐标，而游离型增强子缺乏染色体坐标语境，能否适用需另行验证；摘要亦未涉及跨细胞类型泛化。
- **阅读时核实**：长上下文评测的输入序列如何对齐——是否 padding 到统一长度，YaRN/DRoPE 的位置操作是否区分填充位置与真实碱基位置？这直接决定其位置泛化结论能否迁移到含 padding 的实际部署场景。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.17.774749v1) · [DOI](https://doi.org/10.64898/2026.12.17.774749)

作者：Dahan, E., Bleiweiss, A., Larey, A. et al. (22 authors)
来源标注的末位/通讯作者：Elay Dahan
机构：Applied AI Architecture, NVIDIA, 26 Hakidma, Yokneam 20692, Israel; Faculty of Engineering, Bar-Ilan University, Max and Anna Webb, Ramat Gan 5290002, Israel

### 英文摘要

To capture long-range regulatory dependencies, genomic foundation models (GFMs) have scaled context length mainly through subquadratic or state-space architectural redesigns. However, such architectural modifications require costly end-to-end pretraining and risk discarding distributed regulatory motifs due to distinct biological sequence density. Moreover, unlike large language models that often operate via in-context prompting, GFMs routinely require fine-tuning across numerous diverse downstream tasks, making heavy architectures and massive context lengths computationally prohibitive to deploy and adapt in practice. Meanwhile, low-budget methods for generalizing position encodings beyond observed context lengths, successfully demonstrated in natural language, remain largely underexplored in genomics. To address this gap, we focus specifically on efficient, position-centric extension strategies that scale context length without full long-context pretraining. We evaluate YaRN, which rescales rotary frequencies at inference, and DRoPE, which removes positional encoding after calibration. In addition, we introduce SparsePT, a novel sparse pretraining approach that samples ordered, discontinuous windows from large genomic regions while preserving their true genomic coordinates. We evaluate these methods on standard genomic benchmarks capturing interactions at different scales. We show that post-hoc context extension enables GFMs trained on short contexts to match the performance of native long-context models across lengths from 32K to 1M tokens. Across supervised long-context tasks, low-budget extension methods consistently improve upon GFM baselines. However, a comparison of YaRN, DRoPE, and SparsePT reveals that no single approach dominates, presenting distinct performance trade-offs depending on the downstream task. Overall, our study highlights position generalization as an efficient pathway for scaling GFMs without full long-context pretraining.

---

## 2. Chemical Input Decoupling and Zero-Shot Collapse in CellGemma: A Leakage-Aware Diagnostic Benchmark of Gut Microbial Metabolites

bioRxiv · 预印本 · 2026-12-28 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：对化学扰动基础模型CellGemma做泄漏感知的零样本泛化诊断，与我关注的扰动基础模型/虚拟细胞评估及基础模型失效模式分析直接相关。
- **任务与验证范围**：输入：分子结构（SMILES，含替换/非规范形式等扰动）→ 输出：预测的转录响应谱（差异表达方向与排序）。体系：人类，6 个开放 RNA-seq 队列（21 contrasts、58 个 Split-Control 分区）、95 例原代结肠类器官微阵列（GSE123553，仅作时间锚定、不参与推断）、Caco-2 等。验证范围：零样本跨化合物 regime（SCFAs vs 分布内 HDAC 抑制剂）+ 多队列/多 contrast；细胞类型是否为模型显式输入、是否系统评估跨细胞类型泛化——摘要未说明。
- **核心方法**：泄漏感知式诊断基准：以与肿瘤药物共享 HDAC 抑制机制的菌群代谢物（SCFAs）作机制匹配的零样本压力测试，结合结构打乱/均值偏移基线、实验者选定 oracle 探针与 SMILES 扰动实验，系统解剖扰动基础模型 CellGemma 的失败模式（评估/诊断范式，非新预测模型）。
- **主要发现与证据**：CellGemma 零样本代谢物预测不优于结构打乱或均值偏移基线（16 contrasts，SignAcc@50=0.468–0.472，W-Spearman=−0.024~−0.040），且分布内羧酸类 HDAC 抑制剂同样崩塌（丙戊酸 +0.177、苯丁酸钠 +0.056），支持 ≤10 μM 效力 regime 与语料记忆混淆的假设；Vorinostat oracle 探针在 10/10 丁酸/丙酸 contrasts 上恢复正相关（丁酸 +0.501 vs +0.059），同时暴露 SMILES subword 脆弱性（非规范 SMILES 使 active-gene Jaccard 崩至 0.016/0.061）与多种子一致性在失败案例上反而更高（0.818 vs 0.482–0.613）的评估陷阱。
- **可借鉴点（研究建议）**：其'化学等价但表示不同（非规范 SMILES）即致输出崩塌'的脆弱性探针设计，可启发我用信息等价但表示不同的输入（如不同 padding 或等价重编码序列）检验预训练基因组学模型的表示敏感性，并配以序列打乱基线——此为针对本人课题的推测性建议，论文本身未涉及 DNA 序列或 padding。
- **迁移边界**：原论文任务为 SMILES 化学结构→转录扰动响应（CellGemma、L1000/SciPlex 语料），与我的 DNA 序列→增强子活性任务在输入模态、输出对象与语料上均不同；SMILES subword 脆弱性结论不能直接外推至 DNA tokenizer/padding，效力 regime 记忆化结论亦限于微摩尔肿瘤筛选语料；论文未证明任何跨任务或跨细胞类型泛化（其零样本跨 regime 泛化恰被证伪），可安全迁移的仅是诊断评估框架（打乱基线、机制匹配压力测试、无符号指标陷阱）。
- **阅读时核实**：摘要自述 ≤10 μM 效力 regime 假设与语料记忆相互'混淆'（confounded）——原文是否通过因果性实验（如按训练化合物效力分层、子采样重训或匹配控制分析）区分这两种解释，还是仅停留在相关性证据层面？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.28.777077v1) · [DOI](https://doi.org/10.64898/2026.12.28.777077)

作者：Kato, S., Nishimura, S.
来源标注的末位/通讯作者：Shoji Nishimura
机构：Waseda University

### 英文摘要

Chemical perturbation foundation models such as CellGemma (google/cellgemma-e4b) aim to predict transcriptional responses from molecular structure, yet training on micromolar oncology screens conflates biochemical mechanism generalization with potent-drug memorization. Gut microbial short-chain fatty acids (SCFAs) such as butyrate and propionate share Class I histone deacetylase (HDAC) inhibition with in-distribution oncology drugs, providing a mechanistically matched stress test across potency regimes. Across 2,560 GPU inferences spanning six open human RNA-seq cohorts (21 contrasts, 58 disjoint Split-Control partitions) and non-inferred temporal grounding in 95 primary colon organoid microarrays (GSE123553), strict zero-shot metabolite predictions failed to outperform structure-shuffled or static mean-shift baselines (16 contrasts; SignAcc@50 = 0.468-0.472; W-Spearman = -0.024 to -0.040), revealing three generalizable diagnostic findings. First, in-distribution carboxylic HDAC inhibitors in LINCS L1000 and SciPlex 3 collapsed alongside unseen SCFAs (valproic acid W-Spearman = +0.177; sodium phenylbutyrate = +0.056), refuting simple non-oncology domain mismatch and supporting a <=10 uM screening potency-regime hypothesis confounded with corpus memorization. Second, an experimenter-selected Vorinostat oracle probe recovered positive epithelial concordance across 10/10 butyrate and propionate contrasts (butyrate W-Spearman = +0.501 versus +0.059), outperforming 4/4-corpus non-HDACi anticancer negative controls on matched split_0 contrasts (n = 9; Vorinostat +0.377 versus Trametinib +0.139 and 5-Fluorouracil +0.224, while 5-Fluorouracil also shifted non-HDACi acetate to +0.340 versus Vorinostat -0.208), demonstrating HDACi-enriched functional output recovery above a generic cytostatic prior alongside subword SMILES fragility: 5 uM butyrate Drug SMILES: substitution reduced W-Spearman by 0.463, and non-canonical butyrate SMILES collapsed active-gene overlap to Jaccard = 0.016 and 0.061. Third, multi-seed concordance (Kendall's W) was higher on failed Caco-2 butyrate (0.818) than on accurate Entinostat (0.482-0.613), masking conserved ribosomal (RPL*/RPS*) downregulation (35.1%-42.5% and 45.8%-50.9% despite cohort-inverted top-200 baseline collapse), while unsigned metrics rewarded sign-inverted predictions. These diagnostics establish mechanism-matched stress tests for perturbation foundation models while motivating future physiological metabolite screens.

---

## 3. Generative modeling of microscopy reveals sequence determinants of protein localization

bioRxiv · 预印本 · 2026-12-28 · 相关性 6/10

- **为什么值得看**：Vermeer用自回归生成模型从蛋白序列生成亚细胞定位显微图像，是典型的sequence-to-function建模范式，与我'序列到功能'和'生物序列表示学习'的核心兴趣高度契合。
- **中文笔记**：生成未成功，请参考下方原始摘要。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.28.777043v1) · [DOI](https://doi.org/10.64898/2026.12.28.777043)

作者：Kambhampati, S., Lin, D., Yang, K. K., Zimmermann, E., Singh, S., Lu, A. X., Chen, F.
来源标注的末位/通讯作者：Sandeep Kambhampati
机构：Harvard University

### 英文摘要

Protein sequence encodes information that directs proteins to intracellular compartments, yet the sequence features responsible for protein localization remain unknown for many human proteins. Large-scale fluorescence microscopy datasets pair protein sequences with images of their subcellular localization patterns, providing a way to learn how sequence shapes localization. Here, we show that Vermeer, an autoregressive generative image model, learns sequence determinants of protein localization by generating fluorescence images conditioned on protein sequence and landmark stains of cellular morphology. Vermeer recovers rich spatial features of protein localization, such as single-cell variability in protein localization associated with cell-cycle phase. We interpret Vermeer's learned weights and internal representations and find that Vermeer sharply identifies a diverse range of localization signals, including rare, non-canonical mechanisms of protein localization. Furthermore, Vermeer does so without any supervision from human annotations of compartment labels or targeting signals. Remarkably, although trained on wild-type protein sequences, Vermeer recapitulates experimentally observed changes in localization induced by sequence deletions. By combining attention analysis with systematic in silico mutagenesis, we identify candidate localization sequences in 322 human proteins lacking annotated targeting signals. Furthermore, fine-tuning Vermeer on an optical pooled screen of intrinsically disordered regions reveals how sequence composition and patterning influence nuclear condensate formation. Together, these findings demonstrate that generative models of cellular phenotypes can learn underlying molecular mechanisms and enable virtual perturbation experiments to discover how protein sequence shapes cellular organization.

---

## 4. Encoder-Heavy and Sparse: Allocating Capacity in Encoder-Decoder Protein Language Models

arXiv · 预印本 · 2026-12-26 · 相关性 6/10

- **为什么值得看**：系统评估生物序列基础模型的架构设计选择（编码器容量分配、MoE稀疏层）对下游功能预测的影响，其受控评估范式与我评估基因组基础模型padding策略的项目方法论高度平行
- **中文笔记**：生成未成功，请参考下方原始摘要。

[原文](https://arxiv.org/abs/2612.43002)

作者：Mufan Qiu, Sharmi Banerjee, Athanasios Nikolakopoulos et al. (12 authors)
机构：当前 API 未提供机构信息

### 英文摘要

Protein language models (PLMs) support structure prediction, function annotation and protein engineering. Most widely used PLMs are encoder-only; encoder-decoder PLMs such as ProtT5, Ankh and ProstT5 pair bidirectional sequence representations with conditional sequence prediction. How such a model should divide its capacity, between the encoder and the decoder and between dense and sparse Mixture-of-Experts (MoE) feed-forward layers, has not been measured across model scale and training data. We train 120 encoder-decoder PLMs spanning four scales from 40M to 1B active parameters, three encoder/decoder allocations of a fixed layer budget, dense and MoE feed-forward layers, and 8B to 128B training tokens, and we evaluate them by pre-training loss, zero-shot fitness prediction on 217 ProteinGym deep mutational scanning assays, and 21 supervised tasks. Two allocation rules follow. First, giving five-sixths of the layers to the encoder improves zero-shot fitness prediction in every matched comparison from 8B to 64B tokens, raising mean Spearman correlation by 0.068 for dense and 0.090 for MoE models while using 7-10% fewer active parameters; at the measured 8B-versus-64B endpoints for 100M-500M MoE models, a 5-of-6 model trained on 8B tokens scores at least as high as a symmetric model trained on 64B tokens. Second, MoE lowers the pre-training loss frontier and improves fitness prediction in all five ProteinGym function categories, and encoder-heavy allocation strengthens its advantage on most supervised tasks. Used together, the two rules raise mean ProteinGym Spearman correlation by 0.125 on average over the symmetric dense design, improving every matched comparison. Because protein sequence databases are small relative to current compute budgets, placing capacity in the encoder and in sparse experts gives a data-efficient way to scale encoder-decoder PLMs.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-26 00:00, 2026-12-29 00:00) UTC；抓取 arxiv 3/biorxiv 78/pubmed 10 → 粗筛 23 篇 → LLM 选中 4 篇；arXiv 独立窗口 [2026-12-26 00:00, 2026-12-29 00:00) UTC
