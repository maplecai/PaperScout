# Paper Scout 日报 2026-12-05

共推荐 **4** 篇论文。

## 1. Advancing gene regulatory network inference with a lightweight genomic foundation model

bioRxiv · 预印本 · 2026-12-03 · 相关性 9/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接涉及基因组基础模型和sequence-to-function模型的基准测试与比较，并应用于细胞类型特异性调控网络推断，与我的研究兴趣高度契合。
- **任务与验证范围**：输入：DNA序列及单细胞ATAC-seq/RNA-seq数据 → 输出：细胞类型特异性基因调控网络及候选转录调控因子；研究体系：人类视网膜单细胞图谱；验证范围：跨视网膜细胞类型
- **核心方法**：构建RegBench基准框架，并基于AlphaGenome蒸馏出轻量级S2F模型AlphaGemini，结合单细胞测序数据推断细胞类型特异性基因调控网络。
- **主要发现与证据**：S2F模型整体性能优于DNA语言模型，AlphaGenome表现最佳；蒸馏得到的AlphaGemini保留了约92%的预测性能，推理时间减少10倍，内存消耗减少6.6倍，并在人类视网膜单细胞图谱中成功重建了细胞类型特异性调控网络。
- **可借鉴点（研究建议）**：可借鉴其模型蒸馏策略以平衡增强子活性预测任务中的计算资源与性能，并考虑利用其基准测试框架评估不同padding策略对预训练基因组学模型的影响。
- **迁移边界**：原论文聚焦于基因调控网络推断与模型基准测试，未直接涉及游离型增强子活性预测或padding机制评估。AlphaGemini在视网膜细胞类型上的泛化效果不能直接迁移至其他细胞类型或增强子预测任务，需独立验证。
- **阅读时核实**：AlphaGemini在模型蒸馏和推理过程中对输入DNA序列长度的处理机制是什么？是否涉及padding或截断操作，这些操作对下游调控网络推断的准确性有何潜在影响？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.02.770952v1) · [DOI](https://doi.org/10.64898/2026.12.02.770952)

作者：Li, B., Zhang, K.
来源标注的末位/通讯作者：Kai Zhang
机构：Westlake University

### 英文摘要

Genomic foundation models offer a powerful approach for predicting regulatory function from DNA sequence, but their comparative performance and practical utility remain difficult to assess because existing evaluations lack standardized datasets, interfaces and protocols. Here we develop RegBench, a unified framework for benchmarking and deploying genomic foundation models across diverse regulatory genomics tasks. Using RegBench, we systematically compare sequence-to-function (S2F) models with DNA language models (DLMs) and find that S2F models generally achieve higher performance, with AlphaGenome performing best overall. We further develop AlphaGemini, a compact model distilled from AlphaGenome that retains ~92% of the its predictive performance while requiring 10 times less inference time and 6.6 times less memory. We then apply AlphaGemini to develop s2fgrn, a workflow for cell-type-resolved gene regulatory network inference from single-cell ATAC-seq or RNA-seq data. Applied to a human retinal single-cell atlas, s2fgrn reconstructs cell-type-specific regulatory networks, identifies distinct regulatory programs across retinal cell types and prioritizes candidate transcriptional regulators. Together, RegBench and AlphaGemini provide a unified and scalable framework for evaluating genomic foundation models and applying them to biological discovery.

---

## 2. Measurement allocation and limits of transfer in cross-study single-cell perturbation prediction

bioRxiv · 预印本 · 2026-12-04 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接涉及单细胞扰动预测和虚拟细胞建模，探讨了模型在跨研究场景下的泛化性和迁移限制，与我的研究兴趣高度相关。
- **任务与验证范围**：输入：协调后的单细胞Perturb-seq筛选数据 → 输出：新细胞环境或未测量靶标的转录响应预测；研究物种/细胞体系：摘要未说明物种，提及K562细胞系；验证范围：跨独立研究、跨靶标、跨细胞环境
- **核心方法**：在Context-OOD、Target-OOD和Double-OOD三种设定下，系统评估学习模型与源缩放均值基线的迁移能力及测量分配策略效果。
- **主要发现与证据**：学习模型未持续超越源缩放均值基线；在Target-OOD设定下，开发集最优模型在7,323个面板外靶标上未超越零响应基线；跨4个供体环境分配32个细胞/靶标比集中于单一环境更优；局部锚定扰动可恢复78%的相对增益。
- **可借鉴点（研究建议）**：可借鉴其严格的OOD评估框架（Context-OOD/Target-OOD）和强基线设计思路，用于评估增强子活性预测模型在不同细胞类型间的泛化能力，避免高估迁移性能。
- **迁移边界**：原论文任务为基因扰动后的转录组响应预测，我的任务为DNA序列到增强子活性的预测；其关于扰动测量分配的结论不能直接迁移到序列padding或增强子活性预测中，仅OOD评估方法论和基线设计可参考。
- **阅读时核实**：论文中的“源缩放均值基线”具体是如何构建的？其缩放因子是否依赖未受扰动细胞特征，还是在不同OOD设定下采用了不同的计算策略？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.03.771076v1) · [DOI](https://doi.org/10.64898/2026.12.03.771076)

作者：Zhang, T., Li, Y., Liu, J., Wang, H., Sheng, X., Cai, H.
来源标注的末位/通讯作者：Xiaoqi Sheng
机构：School of Future Technology, South China University of Technology, Guangzhou, China

### 英文摘要

Predicting transcriptional responses to genetic perturbations in new cellular contexts or for unmeasured targets is central to virtual-cell modeling. Here we analyzed harmonized single-cell Perturb-seq screens from independent studies under study-family holdout (Context-OOD), global target holdout (Target-OOD) and their combination (Double-OOD) to determine what transfers from existing measurements and where additional measurements improve prediction. Across held-out study families, a source-scaled mean of measured same-target responses provided a strong baseline that learned models did not consistently outperform. In X-Atlas, finite-cell sampling accounted for an estimated 64% of measured response energy, and the unperturbed-cell features we tested did not reliably predict the response scale required in each query context. At 32 reference cells per target, distributing measurements across four donor contexts improved both response accuracy and target discrimination relative to concentrating them in one. In X-Atlas, profiling eight local anchor perturbations at 32 cells each in every query context recovered 78% of the gain over the donor mean attainable by fitting a single scale to the held-out responses. In Double-OOD, allocating 4,096 cells to local anchors yielded higher response accuracy but slightly lower target discrimination than profiling the evaluation targets in reference contexts. In Target-OOD, gains from prior-informed models were concentrated among targets with reproducible responses, and the model that performed best on the development panel did not outperform a zero-response baseline on 7,323 out-of-panel targets from the same K562 genome-wide screen. The value of additional measurements therefore depends on existing perturbation evidence and on whether the goal is response accuracy or target discrimination.

---

## 3. AlphaGenome 2 predicts the direction, but rarely the presence, of allelic regulatory effects at neurodegenerative risk loci: a pre-specified evaluation

bioRxiv · 预印本 · 2026-12-04 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：对AlphaGenome在调控变异效应预测上的性能进行严格评估，提供了关于模型局限性的实证数据。
- **任务与验证范围**：输入：GWAS风险位点精细定位变异集 → 输出：变异的等位基因调控效应预测（可及性变化方向及排序）；研究物种/细胞体系：人类，涉及皮层细胞、小胶质细胞、多巴胺能神经元、HEK293T、iPSC衍生神经元等；验证范围：跨帕金森病、阿尔茨海默病等多种神经退行性疾病及多种细胞类型，并使用MPRA实验数据进行验证。
- **核心方法**：采用预定义评估方案，对预训练的序列到功能模型（AlphaGenome 2）在精细定位变异集上的等位基因调控效应预测性能进行多阶段检验。
- **主要发现与证据**：模型难以有效区分风险位点内的因果变异与全基因组匹配的无效变异（q=0.38），整体预测可及性效应的区分度有限（排除特定位点后AUROC=0.54）；但在高置信度预测中，其预测调控活性变化方向的可靠性较高（HEK293T中76%，iPSC神经元中68%匹配）。
- **可借鉴点（研究建议）**：该论文采用的“预定义评估标准”和针对不同细胞类型条件化模型输入的策略，可为我评估预训练模型在不同细胞类型增强子活性预测中的鲁棒性提供参考框架。
- **迁移边界**：原论文聚焦于预训练模型对等位基因变异效应的预测与排序，而我的研究关注游离型增强子活性预测及padding策略影响。模型在变异方向预测上的优势不能直接迁移至增强子绝对活性预测任务，且其在不同细胞类型间的表现差异需在我的特定任务中重新验证，不能视为已证明的泛化能力。
- **阅读时核实**：AlphaGenome 2 在进行条件化预测（如基于单核测序图谱）时，其模型输入序列的上下文窗口或padding处理方式是否会影响等位基因效应的预测稳定性？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.03.771044v1) · [DOI](https://doi.org/10.64898/2026.12.03.771044)

作者：Guix, F. X.
来源标注的末位/通讯作者：Francesc X. Guix
机构：Department of Bioengineering, Institut Quimic de Sarria (IQS), Universitat Ramon Llull (URL), Barcelona, Spain

### 英文摘要

Sequence-to-function models are used to nominate causal variants at genome-wide association study (GWAS) loci, but their performance at neurodegenerative risk loci has not been tested against pre-specified criteria. From fine-mapped credible sets for Parkinson's disease, Alzheimer's disease and related dementias, and dementia with Lewy bodies, we evaluated AlphaGenome 2 in five stages, each with a plan frozen before querying the model. Credible-set variants were not predicted to be more disruptive than genome-wide matched null variants in cortical cell types (minimum q = 0.38), although the positive control, BIN1 rs6733839, was recovered in microglia. Conditioning the model on substantia nigra single-nucleus profiles nominated a dementia with Lewy bodies SNCA 5' signal in dopaminergic neurons (z = 5.39), but it did not survive a linkage-disequilibrium block null, read-depth matching or published allelic data. Against massively parallel reporter assays (MPRA) of Alzheimer's disease and progressive supranuclear palsy loci, predicted accessibility effects separated allele-skewed from null variants within loci (AUROC 0.59), but 95% of comparisons came from the MAPT locus; excluding that locus and the MHC, it was 0.54 (P = 0.13). The direction of strong predictions was more reliable. Top-quartile predictions matched the measured direction for 76% of skewed variants in HEK293T cells, and for 68% in a pre-specified replication in an independent MAPT MPRA in iPSC-derived neurons (P = 0.006). Two further HEK293 assays showed no signal. AlphaGenome 2 is more useful for predicting which allele raises regulatory activity at high-scoring variants than for ranking all variants in a risk locus.

---

## 4. Highly informative gene embeddings via reference-aware encoding and self-supervised learning: training RAVENs

bioRxiv · 预印本 · 2026-12-03 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：涉及基因组的表示学习和自监督学习，虽然侧重于变异嵌入而非增强子活性，但表示学习方法可能对我有启发。
- **任务与验证范围**：输入：个体基因组相对于参考基因组的变异（PLUME编码） → 输出：基因/变异的潜在嵌入表示。研究物种/细胞体系：人类、动物、细菌遗传数据。验证范围：跨物种验证（分类任务与可视化），摘要未说明是否跨细胞类型。
- **核心方法**：基于参考感知的确定性无损变异编码（PLUME），结合自监督学习（SEED，含预测与自编码目标）压缩变异token生成基因嵌入。
- **主要发现与证据**：相比全序列和VCF文件，特征宽度分别减少高达600倍和8.0-14258倍；嵌入空间中序列按基因和血统聚类，方向编码突变特征，且与表型及临床差异相关。
- **可借鉴点（研究建议）**：PLUME的“参考感知”编码思路（仅编码与参考的差异而非全序列）可启发我们在预训练基因组学模型中探索减少冗余输入和padding依赖的替代方案。
- **迁移边界**：原论文针对个体基因组变异生成基因级嵌入，输入为离散变异集合；我的任务输入为连续DNA序列片段预测细胞特异性增强子活性。变异编码范式无法直接迁移至原始序列到功能的预测，且论文未涉及表观遗传或细胞类型特异性泛化。
- **阅读时核实**：PLUME编码是否依赖固定的参考基因组坐标？在处理高度可变的非编码调控区域时，该编码方式是否会因参考偏差而丢失关键序列上下文？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.03.771065v1) · [DOI](https://doi.org/10.64898/2026.12.03.771065)

作者：Tshimanga, L. F., Nucera, V., Fratti, R. et al. (9 authors)
来源标注的末位/通讯作者：Louis Fabrice Tshimanga
机构：University of Padua

### 英文摘要

We present Reference-Aware Variant Embedding Networks (RAVENs). Human genomes share a 3 billion base-pairs reference template punctuated by an average of 5-7 million individual variations, primarily comprising single nucleotide polymorphisms (SNPs) and insertion or deletions. Due to redundancies in the genetic code, non-coding regulatory function and unknown roles, it is extremely difficult to map how these sequence-level variations propagate across genomic, transcriptomic, and proteomic strata to dictate phenotype. Directly correlating millions of high-dimensional features with specific outcomes has severe computational bottlenecks; traditional Genome-Wide Association Studies (GWAS) are constrained by multiple-testing burdens to yield candidate sources. While deep learning can capture complex non-linear interactions, standard sequence models face severe scaling trade-offs between quadratic attention mechanisms and inefficient long-context recurrence when processing long stretches of DNA, in the absence of a priori filtering heuristics. In this study we focus on efficiently representing all SNPs that differentiate an subject's gene from its reference. The final representation must entail known phenotypical differences due to sequence differences, and possibly uncover new relationships between genotype and phenotype. We first develop Positional-CDF, Locus-frame, Unit-base, and Mutation-type Encoding (PLUME), a deterministic, lossless encoding of genetic differences from a reference. We then train RAVEN models to process and compress PLUME tokens with Self-supervised Embedding of EDits (SEED), obtaining a rich latent space of Single Nucleotide Variants through predictive and autoencoding objectives. The informativeness of RAVEN embeddings is validated on human, animal and bacterial genetic data via classification tasks and visualizations. PLUME and RAVEN allow for reductions up to x600 and x8.0-14,258 in feature width, compared to full-sequence and Variant Call Files, respectively. Our results show that sequences projected in SEED-induced vector spaces are clustered by genes and ancestry, with directions that encode the number, position, and contents of mutations. Aggregating gene representations for each individual, we obtain biometric identifiers, clustered by interpretable external features. Across experiments with data of several species, separate regions of the embedding spaces are associated with phenotype and clinical differences. PLUME and SEED are naturally extended to Insertion-Deletion mutations, non-coding RNA and amino-acid sequences. The computational compactness of RAVENs may foster a democratization of transfer learning, fine-tuning and total pretraining of models tailored to application domain, as well as lowering the costs of scaling foundation models.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-02 00:00, 2026-12-05 00:00) UTC；抓取 biorxiv 155/pubmed 60 → 粗筛 20 篇 → LLM 选中 4 篇；arXiv 独立窗口 [2026-11-27 00:00, 2026-12-05 00:00) UTC

> 抓取异常：arxiv: HTTPSConnectionPool(host='export.arxiv.org', port=443): Read timed out. (read timeout=60)。本期可能不完整。