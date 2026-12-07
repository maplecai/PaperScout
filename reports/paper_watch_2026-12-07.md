# Paper Scout 日报 2026-12-07

共推荐 **3** 篇论文。

## 1. Scale-Resolved Diagnostics Reveal the Operational Boundaries of Plant Genomic Language Models

arXiv · 预印本 · 2026-12-04 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：评估了基因组语言模型在不同尺度上的性能边界，与评估预训练基因组基础模型的活跃项目高度相关。
- **任务与验证范围**：输入：基因组变异/序列 → 输出：变异约束评分及分子后果/性状关联预测；物种/细胞体系：水稻、拟南芥、玉米；验证范围：跨物种与多性状，摘要未说明是否跨细胞类型
- **核心方法**：在序列、分子后果和性状关联三个尺度上，利用探测器和下游评估检验预训练植物基因组语言模型
- **主要发现与证据**：模型能读取密码子位置（准确率85-97%）并区分终止突变（AUC 0.70-0.82），但难以区分错义或剪接位点变异（0.48-0.59），且基因级评分与GWAS统计量几乎不相关（|ρ| ≤ 0.08）
- **可借鉴点（研究建议）**：其多尺度评估框架（尤其是非编码区开放染色质分析）可为我评估预训练模型在增强子活性预测中的操作边界提供方法借鉴
- **迁移边界**：原论文聚焦植物变异效应与性状关联，未涉及特定细胞类型增强子活性或padding策略，其跨物种泛化结论不能直接迁移至我的DNA序列/增强子/padding任务
- **阅读时核实**：论文在评估非编码区变异时，是否考虑了不同细胞类型或组织特异性的表观遗传特征（如开放染色质）对模型评分的影响？

[原文](https://arxiv.org/abs/2612.07703)

作者：Dasol Kim, Yoon Kyung Lee, Hee-Jong Koh, Tae In Ahn
机构：当前 API 未提供机构信息

### 英文摘要

Genomic language models (gLMs) capture conservation and sequence grammar and are proposed for crop breeding, but whether their scores reach molecular consequences or complex traits is largely untested in breeding-scale panels. We evaluated three plant gLMs (GPN, PlantCaduceus, AgroNT; PlantCAD2 and a grass-trained GPN in some tests) at three scales (sequence, molecular consequence and trait association) in rice (222 accessions, 5 traits), Arabidopsis (1001 Genomes, 6 traits) and maize (229-236 lines, 3 traits). Probes on frozen encoders read codon position (accuracy 85-97%). Scores separated stop-gain from synonymous variants (AUC 0.70-0.82) but barely missense or splice-site variants (0.48-0.59), and consequence-class probes underperformed a codon-only baseline. Most-constrained non-coding variants were depleted in open chromatin in 19 of 21 model-tissue comparisons, whereas alignment conservation was enriched in all five contexts tested (significantly in three). Only among maize SNPs alignable across angiosperms were model scores also enriched. Gene-level scores were nearly uncorrelated with GWAS statistics ($|ρ| \leq 0.08$), constrained rice variants were not enriched among trait-associated ones (0.8- to 1.1-fold), GPN's top SNP at association loci was the lead no more often than chance, and embeddings rarely exceeded both genomic best linear unbiased prediction and control projections of the genotypes. A GPN trained within the target clade had higher coding-constraint enrichment in all three species and slightly higher trait association in two. Variants scored as most damaging were concentrated among rare variants (odds ratio 1.4-5.7), which our association scans excluded. In these panels, gLMs read sequence grammar and flagged stop-gain variants but not common trait-associated ones.

---

## 2. CrispyDrug: A Causal Framework for Learning Shared Representations of Genetic and Chemical Perturbations

arXiv · 预印本 · 2026-12-03 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：提出因果框架学习遗传和化学扰动的联合表征，与单细胞扰动的研究兴趣相关。
- **任务与验证范围**：输入：单细胞转录组遗传与化学扰动数据 → 输出：扰动联合表示及处理后基因表达预测；研究物种/细胞体系：K562白血病细胞系；验证范围：仅在K562细胞系中验证，未跨细胞类型
- **核心方法**：基于因果推断的两阶段表示学习框架，通过预测处理后表达并平衡扰动类型来学习联合表示，再使用特定解码器映射回不同扰动
- **主要发现与证据**：在K562细胞系中，CrispyDrug能捕获异质转录反应，预测性能优于现有扰动模型，且其联合表示能通过转录效应的相似性将遗传和化学扰动联系起来
- **可借鉴点（研究建议）**：论文中对不同扰动类型进行表示平衡的思路，可推测在处理不同细胞类型的增强子活性预测时，平衡不同来源的表观遗传特征表示可能有助于提升模型泛化能力
- **迁移边界**：原论文针对单细胞转录组扰动建模，而我的研究聚焦DNA序列到增强子活性的映射及预训练模型padding影响，两者数据模态和任务目标不同，其因果平衡方法不能直接迁移，跨细胞类型泛化也未在原论文中验证
- **阅读时核实**：论文在第一阶段如何具体实现“对扰动类型进行表示平衡”，这种平衡机制是否依赖于特定的扰动数据分布，在数据不平衡时表现如何？

[原文](https://arxiv.org/abs/2612.06605)

作者：Frederic Saab, Valentyn Melnychuk, Jonas Schweisthal, Stefan Feuerriegel, Dieter Saur
机构：当前 API 未提供机构信息

### 英文摘要

Large-scale single-cell RNA-seq perturbation datasets provide detailed measurements of how interventions alter cellular state. However, existing perturbation models typically focus on either genetic or chemical perturbations, while causal methods for jointly modeling both perturbation types are missing. Here, we introduce CrispyDrug, a novel causal framework for learning joint representations of genetic and chemical perturbations from single-cell transcriptomic data. CrispyDrug treats both perturbation types as interventions on a shared cellular outcome and learns representations through their effects on post-treatment gene expression. Our framework proceeds in two stages. (1) First, it learns perturbation representations by predicting post-treatment expression and, at the same time, balances the representations wrt. to the perturbation type. (2) Second, it trains perturbation-type-specific decoders that map the joint representations back to genetic or chemical perturbations. Across large-scale experiments in the K562 leukemia cell line, we find that CrispyDrug captures heterogeneous transcriptional responses and achieves stronger predictive performance than existing perturbation models. By analyzing the learned latent space and cross-perturbation retrieval, we further find that the joint representation links genetic and chemical perturbations through similarities in their transcriptional effects. To the best of our knowledge, CrispyDrug is the first framework to jointly model both genetic and chemical perturbations in single-cell transcriptomics with an explicit causal interpretation.

---

## 3. General-purpose language models predict variant effects across molecular systems

arXiv · 预印本 · 2026-12-04 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：基准测试通用语言模型在变异效应预测上的性能，与变异效应预测及基础模型的研究兴趣相关。
- **任务与验证范围**：输入：分子系统序列（含突变） → 输出：变异效应预测；研究物种/细胞体系：摘要未说明；验证范围：跨多种分子系统，涵盖零样本、少样本及多轮反馈引导的候选选择。
- **核心方法**：基于零样本、少样本及多轮反馈引导机制的通用语言模型基准测试范式。
- **主要发现与证据**：通用语言模型在变异效应预测上达到或超越专用生物模型，且分析表明其性能依赖于模型内置的通用生物学知识与推理能力。
- **可借鉴点（研究建议）**：在评估预训练基因组学模型（如padding影响）时，可借鉴其基准测试设计，探究模型性能提升是源于对序列结构的死记硬背还是具备真实的生物学推理能力。
- **迁移边界**：原论文聚焦通用大语言模型对‘变异效应’的零/少样本预测，而我的研究聚焦‘增强子活性’预测及‘padding’机制评估。通用语言模型的推理能力迁移到特定DNA序列的表观遗传调控预测上存在跨任务边界，不能直接假设其能处理复杂的细胞类型特异性增强子活性。
- **阅读时核实**：论文中通用语言模型在处理不同分子系统时，其输入序列长度限制或特殊token处理方式（类似padding机制）是否对预测性能产生了显著影响？

[原文](https://arxiv.org/abs/2612.07874)

作者：Yanjie Huang, Mengyan Chen, Yunpeng Xia et al. (12 authors)
机构：当前 API 未提供机构信息

### 英文摘要

General-purpose language models are emerging as promising tools for predicting mutational effects. Here, we benchmarked their performance across diverse molecular systems under zero-shot and few-shot settings, as well as multi-round feedback-guided candidate selection. These models matched or outperformed specialized biological models, and further analyses indicate that general biological knowledge and reasoning underpin this performance.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-04 00:00, 2026-12-07 00:00) UTC；抓取 arxiv 96/biorxiv 64/pubmed 24 → 粗筛 8 篇 → LLM 选中 3 篇；arXiv 独立窗口 [2026-11-30 00:00, 2026-12-07 00:00) UTC
