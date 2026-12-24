# Paper Scout 日报 2026-12-24

共推荐 **2** 篇论文。

## 1. CREST: Contrastive Metric Learning for Perturbation Modeling and Retrieval

arXiv · 预印本 · 2026-12-23 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接命中我single-cell perturbation的研究兴趣：用对比度量学习建模扰动响应，并在未见细胞系上做泛化检索，与跨细胞类型泛化问题高度相通。
- **任务与验证范围**：输入：上下文条件化的扰动查询（基因/化合物扰动 + 细胞上下文）与实测转录响应谱（L1000 / Perturb-seq）；输出：基于共享几何空间的相似度候选检索排序，并延伸至近邻检索式的转录响应预测。体系：LINCS L1000 细胞系（上下文扩展至 92 个细胞系-模态对）及多上下文单细胞 Perturb-seq 基准；物种摘要未明说（数据源通常为人类细胞系）。验证范围：明确跨上下文——细胞系留出（cell line holdout）与未见上下文检索。
- **核心方法**：对比度量学习框架：将扰动查询与转录响应共嵌入同一几何空间，以对比对齐（而非逐点重建损失）学习可跨未见上下文泛化的相似性度量，统一支撑候选检索与响应预测。
- **主要发现与证据**：LINCS L1000 细胞系留出检索上显著优于全部评估基线；上下文多样性增至 92 个细胞系-模态对时检索性能近线性提升，而容量匹配的逐点模型几乎持平；在多上下文 Perturb-seq 逆扰动检索基准上优于 13 个基线中的 12 个、与最优方法接近持平（且训练所用上下文更少）；近邻检索式响应估计达到或超过专用预测模型。
- **可借鉴点（研究建议）**：可推测：我的跨细胞类型增强子活性预测若从逐点回归损失转向「序列特征-表观状态」对比对齐的度量学习，或可缓解逐点损失缺乏几何约束、模式坍缩的问题并改善对未见细胞类型的泛化——此为基于该文范式的推测，需自行实验验证，非论文已证明的结论。
- **迁移边界**：原论文任务是基于表达谱的扰动检索与响应预测，输入为扰动+上下文而非 DNA 序列，与我的序列→增强子功能任务在输入模态上不同；其跨细胞系泛化结论仅在扰动检索任务上得到证明，不能直接当作序列模型跨细胞类型泛化的证据；padding 对预训练基因组学模型的影响完全不在本文范围内。可迁移的是对比对齐的目标函数设计与跨上下文留出评估协议，而非其具体性能结论。
- **阅读时核实**：CREST 的上下文条件化与对比损失具体如何实现（细胞系信息如何注入查询嵌入、负样本是否跨上下文采样、是否有难负样本策略），其跨上下文泛化主要归因于对比目标本身还是上下文条件化设计——这决定该范式能否有效迁移到我的序列-细胞类型增强子任务。

[原文](https://arxiv.org/abs/2612.38195)

作者：An Wang, David Richmond, Meena Subramanian, Alexander P. Wu
机构：当前 API 未提供机构信息

### 英文摘要

In target and drug discovery, the vast combinatorial space of genetic and compound perturbations makes exhaustive screening intractable, positioning candidate retrieval -- the in silico prioritization of promising conditions for physical validation -- as a central practical application. Yet current models frequently fail to rank candidates reliably across unseen cellular contexts, suffering from mode collapse, a behavior encouraged by pointwise reconstruction losses that lack geometric constraints to separate distinct perturbation signatures. We present CREST (Contrastive Retrieval of Expression State Transitions), a metric learning framework that co-embeds context-conditioned perturbation queries and measured transcriptional responses via contrastive alignment, learning a shared geometry that separates distinct conditions for similarity-based candidate ranking. On LINCS L1000 profiles, CREST substantially outperforms all evaluated baselines on candidate retrieval under cell line holdout, and as context diversity scales to 92 cell line-modality pairs, CREST exhibits near-linear gains in retrieval, while capacity-matched pointwise models remain nearly flat. Beyond candidate ranking, CREST's discriminative space flexibly extends to transcriptional response prediction: retrieving nearest-neighbor reference profiles for unseen queries yields response estimates that match or outperform dedicated models. Moreover, CREST extends natively to multi-context single-cell Perturb-seq: on a recently released benchmark for inverse perturbation retrieval across unseen contexts, it significantly outperforms 12 of 13 baselines and achieves near-parity with the top method despite training on fewer cellular contexts. Overall, CREST highlights contrastive metric learning as an effective, scalable foundation for candidate prioritization and perturbation response prediction within a single geometric framework.

---

## 2. StrandXAI: Motif Localization, Spacing Generalization, and Strand Robustness in Genomics

arXiv · 预印本 · 2026-12-22 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统评估预训练 DNA 编码器的 motif 定位、间距泛化与链方向鲁棒性，与其“评估输入处理策略如何影响基因组基础模型”的当前项目在方法学上高度平行。
- **任务与验证范围**：输入→输出：含已知基序的DNA序列→二分类预测及归因定位结果（12组匹配实验配置，具体任务与数据构成摘要未说明）；另含7,949例国家留出的利福平耐药分离株基因组→耐药性预测（物种摘要未明示）。研究体系：合成基序任务+临床耐药评估；验证范围：匹配配置间受控对照与跨国留出临床验证；未涉及细胞类型，跨细胞类型泛化摘要未说明。
- **核心方法**：系统性实证基准研究：在相同训练预算下对比膨胀卷积感受野（25→71bp）、归因方法（in silico mutagenesis与均匀基线Integrated Gradients）及反向互补增强对基序定位、间距泛化、链鲁棒性的影响。
- **主要发现与证据**：感受野25→71bp使错误间距拒绝率从19.0%升至89.0%，但小感受野模型在85.1%的正例评估中仍被ISM定位出双基序，且12组定位比较中11组被均匀基线IG偏好；预训练DNA编码器可定位准确却仍出现间距相关预测错误；临床任务中反向互补增强将预测一致性从38.09%提升至97.60%而前向AUROC几乎不变。核心结论：基序定位不是可靠的模型选择标准，关系泛化、判别力与链一致性需独立评估。
- **可借鉴点（研究建议）**：（推测性建议，非论文已证结论）评估预训练模型及其padding变体时，不宜仅以归因定位/基序恢复质量作为模型优劣判据，可补充上下文-间距敏感性测试与链一致性检查——padding可能改变有效上下文长度，而这类关系性缺陷恰恰不会被定位指标暴露。
- **迁移边界**：原论文任务为合成基序间距实验与临床耐药分类，既非增强子活性预测，也未研究padding策略或跨细胞类型泛化；'定位准确≠关系泛化'仅在其配置下证明，迁移到我的序列-增强子任务需自行验证；反向互补增强的收益仅在耐药任务中成立，增强子训练数据通常已含RC增强，不可直接等同。
- **阅读时核实**：预训练DNA编码器实验具体涉及哪些模型、'定位准确但间距预测错误'如何定义与量化、输入长度与padding是否受控——这直接决定该发现能否支撑我的padding研究。

[原文](https://arxiv.org/abs/2612.37993)

作者：Sepehr Salem Ghahfarokhi, Mohammed Nayeem Uddin, M. Moein Esfahani, Amir Sabbaghziarani, Armin Mikler, Raj Sunderraman, Murray Patterson, Mohammed Alser
机构：当前 API 未提供机构信息

### 英文摘要

Attribution-based explanation methods are widely used to identify relevant sequence features in genomic deep learning models. However, accurate motif localization does not necessarily reflect a model's ability to learn relationships between genomic features. In this work, we present StrandXAI, a systematic empirical investigation of motif localization, spacing generalization, and reverse-complement robustness in genomic models. Across 12 matched experimental configurations, increasing the convolutional receptive field from 25 to 71 bp through dilation improves incorrect-spacing rejection from 19.0% to 89.0% under identical training budgets. Despite this substantial difference, in silico mutagenesis identifies both motifs in 85.1% of positive-example evaluations of the smaller-field model, while uniform-baseline Integrated Gradients favors this model in 11 of 12 localization comparisons. Experiments with pretrained DNA encoders further reveal that accurate motif localization can coexist with spacing-related prediction errors. In a complementary clinical evaluation involving 7,949 country-held-out rifampicin-resistance isolates, reverse-complement augmentation improves prediction agreement from 38.09% to 97.60% with minimal change in forward AUROC. These findings highlight the limitations of motif localization as a criterion for model selection and motivate the independent evaluation of relational generalization, predictive discrimination, and strand consistency in genomic explainable artificial intelligence.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-21 00:00, 2026-12-24 00:00) UTC；抓取 arxiv 61/pubmed 75 → 粗筛 14 篇 → LLM 选中 2 篇；arXiv 独立窗口 [2026-12-21 00:00, 2026-12-24 00:00) UTC

> 抓取异常：biorxiv: 500 Server Error: Internal Server Error for url: https://api.biorxiv.org/details/biorxiv/2026-12-21/2026-12-23/210。本期可能不完整。