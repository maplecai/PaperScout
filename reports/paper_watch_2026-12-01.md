# Paper Scout 日报 2026-12-01

共推荐 **8** 篇论文。

## 1. Modeling cis-regulatory variation in human brain enhancers across a large Parkinson's Disease cohort

bioRxiv · 预印本 · 2026-11-30 · 相关性 9/10

**研究关联：当前课题直接相关**

- **为什么值得看**：使用sequence-to-function模型预测变异对细胞类型特异性脑增强子功能的影响，与增强子活性预测和跨细胞类型泛化高度相关。
- **任务与验证范围**：输入：含顺式调控变异的基因组序列 → 输出：变异对增强子可及性影响的预测及功能分层。物种/体系：人类前扣带皮层与黑质的多细胞类型。验证范围：跨细胞类型及跨脑区验证。
- **核心方法**：整合多组学QTL数据鉴定变异，并采用序列到功能深度学习模型结合可解释性方法预测并分层变异的调控效应。
- **主要发现与证据**：鉴定出53,841个高置信度变异可调节细胞类型特异性增强子可及性；序列到功能模型能直接从序列准确预测变异影响，且多数变异以细胞类型特异性方式破坏转录因子结合位点。
- **可借鉴点（研究建议）**：其利用序列到功能模型预测变异效应并进行细胞类型特异性分层的范式，可启发我探索虚拟表观遗传特征在跨细胞类型增强子活性预测中的可解释性应用。
- **迁移边界**：原论文聚焦人类脑组织遗传变异对增强子可及性的影响，我的研究关注游离型增强子活性预测及预训练模型padding影响，两者在输入形式（变异位点vs游离序列）和评估重点上存在差异，不能直接假设跨任务泛化成立。
- **阅读时核实**：原文使用的序列到功能模型在处理输入序列时是否涉及padding策略，以及模型对变异效应的预测是否受序列上下文长度或padding方式的影响？

[原文](https://www.biorxiv.org/content/10.64898/2026.03.15.711881v1) · [DOI](https://doi.org/10.64898/2026.03.15.711881)

作者：Sigalova, O. M., Pancikova, A., De Man, J. et al. (31 authors)
来源标注的末位/通讯作者：Stein Aerts
机构：VIB Center for AI & Computational Biology (VIB.AI)

### 英文摘要

Genome-wide association studies (GWAS) have linked more than hundred non-coding genomic loci to Parkinson's disease (PD) risk. Deciphering their functional impact on gene regulation requires cell type-aware modeling approaches to assess the effects of sequence variation on enhancer function and target gene expression. To address this challenge, we generated a comprehensive matched dataset from 190 human donors (115 controls and 75 PD), comprising long-read whole-genome sequencing alongside single nucleus multiome atlases (snATAC-seq and snRNA-seq for 3.1 and 1.1 million nuclei respectively) of the anterior cingulate cortex and substantia nigra. By integrating chromatin accessibility quantitative trait loci (caQTL), DNA methylation QTL (meQTL), and allele-specific chromatin accessibility (ASCA), we identified 53,841 high-confidence cis-acting genetic variants that modulate cell type-specific enhancer accessibility in one or both brain regions. We then demonstrate that sequence-to-function models can accurately predict the impact of these variants directly from the genomic sequence. Novel explainability approaches allowed stratifying these variants according to their regulatory function, with the majority disrupting specific transcription factor binding sites in a cell type specific manner. Integrating these "enhancer variants" (EV) with eQTL mapping and gene locus modeling linked a subset of EVs to their target genes. Finally, we applied these models to prioritize regulatory variants at known PD GWAS loci, bypassing statistical limitations in rare disease-relevant populations like dopaminergic neurons. All together, we establish a unique resource and new sequence modeling strategies to interpret functional non-coding variation in the human brain.

---

## 2. Haplotype-resolved expression provides a cis-specific benchmark for sequence-to-function models

bioRxiv · 预印本 · 2026-11-30 · 相关性 9/10

**研究关联：方法可借鉴**

- **为什么值得看**：提出单倍型对比评估框架来隔离顺式调控效应，直接评估Enformer和AlphaGenome等S2F模型。
- **任务与验证范围**：输入：单倍型分辨率的DNA序列 → 输出：顺式调控效应预测评估；研究物种/细胞体系：摘要未说明（基于GTEx和MAGE数据推测为人类组织）；验证范围：跨GTEx和MAGE数据集，未明确说明是否跨细胞类型
- **核心方法**：提出单倍型对比评估框架，通过等位基因特异性表达分离顺式调控效应以评估现有S2F模型。
- **主要发现与证据**：在无需微调的情况下，现有S2F模型在单倍型对比框架下展现出显著更好的个性化调控效应预测性能，证明单倍型分辨率表达是更直接的基准。
- **可借鉴点（研究建议）**：可借鉴其分离混杂因素以更纯粹评估模型顺式调控预测能力的思路，用于剥离非序列因素对增强子活性预测模型评估的干扰。
- **迁移边界**：原论文任务为变异效应/基因表达预测的评估框架，而我的任务为增强子活性预测及padding影响评估，该单倍型对比方法不能直接平移到游离型增强子活性预测或padding评估上，需注意任务边界的差异。
- **阅读时核实**：该单倍型对比评估框架在处理不同细胞类型时，是否考虑了细胞类型特异性的trans效应，以及如何定义cis-regulatory effects的边界？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.27.769793v1) · [DOI](https://doi.org/10.64898/2026.11.27.769793)

作者：Xu, Z., He, C., Zhang, Y., Hua, R., Wang, K.
来源标注的末位/通讯作者：Kai Wang
机构：University of Pennsylvania

### 英文摘要

Current evaluations of sequence-to-function (S2F) models such as Enformer, Borzoi and AlphaGenome conflate cis-regulatory effects with trans-acting and environmental variation, underestimating their ability to predict personalized regulatory effects. We introduce a haplotype-contrast evaluation framework to isolate cis-regulatory effects, revealing substantially better performance of existing S2F models without fine-tuning across GTEx and MAGE data. We conclude that haplotype-resolved expression provides a more direct benchmark for regulatory variant effect prediction.

---

## 3. Paired protein and regulatory DNA sequences predict TF perturbation responses shared across cellular contexts

bioRxiv · 预印本 · 2026-11-30 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：结合TF蛋白序列和调控DNA序列预测TF扰动响应，涉及sequence-to-function建模和单细胞扰动预测。
- **任务与验证范围**：输入：TF氨基酸序列 + 基因TSS周围DNA序列 → 输出：跨7种人类细胞环境的平均TF扰动转录响应；研究物种/细胞体系：人类，7种细胞环境；验证范围：留出TF和留出基因的交叉验证，跨7种细胞环境评估平均响应预测
- **核心方法**：提出TF-RISE，一种基于配对蛋白质与调控DNA序列的sequence-to-function预测框架
- **主要发现与证据**：在TF和基因双重留出下，TF-RISE优于预测基因平均响应的基线；打乱序列会降低性能；对更多细胞环境的响应取平均能提升预测效果；归因分析在DNA和TF蛋白中均识别出已知调控区域
- **可借鉴点（研究建议）**：将蛋白质序列与DNA序列配对联合建模的范式，可启发我在增强子活性预测中探索反式因子与顺式调控元件的联合特征表征
- **迁移边界**：原论文任务是预测TF扰动响应均值且依赖蛋白质序列输入，而我的任务是DNA序列的增强子活性预测及padding评估。原论文跨7种细胞环境的泛化是针对“平均化”的扰动响应，不能直接等同于我的模型在跨细胞类型增强子活性预测上的泛化能力
- **阅读时核实**：模型在处理不同基因TSS侧翼DNA序列时，是否采用了固定长度的截断或padding策略？该策略如何影响预测性能和序列归因结果？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.29.770097v1) · [DOI](https://doi.org/10.64898/2026.11.29.770097)

作者：Mizukoshi, C., Kojima, Y., Yuki, S., Liu, Z., Hayashi, S., Shimamura, T.
来源标注的末位/通讯作者：Teppei Shimamura
机构：Department of Computational and Systems Biology, Division of Biological Data Science, Medical Research Laboratory, Institute of Integrated Research, Institute o

### 英文摘要

Predicting transcriptional responses to transcription factor (TF) perturbation from protein and regulatory DNA sequences is a challenge for sequence-to-function modeling. It remains unclear whether pairing the protein sequence of a perturbed TF with the regulatory DNA of each responding gene can predict responses when both the TF and the gene are held out from training. These responses also depend on cellular context, which is not fully specified by protein and DNA sequences alone. Here, we developed TF-RISE, a sequence-to-function framework that predicts the mean TF perturbation response across seven human cellular contexts. The model uses the amino acid sequence of the perturbed TF and the DNA sequence surrounding each gene's transcription start site (TSS). With both TFs and genes held out from training, TF-RISE outperformed a baseline that predicted each gene's mean response across TF perturbations. Prediction performance decreased when either TF or TSS sequence assignments were shuffled. Prediction improved as responses were averaged across more cellular contexts. Sequence attribution analysis showed correspondence with candidate cis-regulatory elements in DNA and with regulatory regions in TF proteins. These results show that perturbation responses for held-out TFs and genes are partly predictable from paired protein and regulatory DNA sequences.

---

## 4. CARD: causal representation and continuous dynamics for generalizable cellular perturbation response prediction

bioRxiv · 预印本 · 2026-11-30 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：提出生成式框架结合因果表征和连续动力学预测单细胞扰动响应，直接命中虚拟细胞和扰动预测兴趣。
- **任务与验证范围**：输入：初始细胞状态、扰动基因语义、局部因果调控上下文 → 输出：扰动后的细胞状态（连续转换轨迹）；研究物种/细胞体系：摘要未说明；验证范围：5个单细胞扰动数据集，涵盖单基因、双基因及未见扰动，并跨遗传扰动与药物诱导反应。
- **核心方法**：结合因果调控表示与整流流模型的生成式框架，建模未扰动到扰动状态的连续动力学转换。
- **主要发现与证据**：在5个单细胞扰动数据集上，CARD在单基因、双基因及未见扰动预测中均优于既有方法，且对细胞周期系统偏差具有鲁棒性，并能泛化至药物诱导的转录反应。
- **可借鉴点（研究建议）**：将因果调控上下文与连续动力学结合的思路，或许可用于构建不同细胞类型间表观遗传特征转换的虚拟模型，以提升增强子活性的跨细胞类型泛化能力。
- **迁移边界**：原论文针对单细胞转录组扰动响应预测，依赖初始状态和扰动语义；我的研究基于DNA序列预测增强子活性并评估padding影响，两者输入模态与任务目标不同，其因果表示与连续动力学方法不能直接平移，跨模态泛化未经验证。
- **阅读时核实**：CARD中的“局部因果调控上下文”具体是如何获取和表示的？这种表示是否依赖于先验的基因调控网络知识？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.26.769387v1) · [DOI](https://doi.org/10.64898/2026.11.26.769387)

作者：Fan, L., Wang, Y., Yin, C. et al. (13 authors)
来源标注的末位/通讯作者：Huiyan Sun
机构：Jilin University

### 英文摘要

Predicting cellular responses to genetic perturbations remains challenging because systematic variation can obscure perturbation-specific effects, while endpoint-based models provide limited insight into how interventions reshape cellular states. Here we introduce CARD, a generative framework coupling causal regulatory representation with continuous dynamics to model perturbation-induced responses. CARD integrates initial cellular state, perturbed-gene semantics and local causal regulatory context to condition a rectified-flow model of continuous transitions from unperturbed to perturbed states. Across five single-cell perturbation datasets, CARD consistently outperformed established methods for single-gene, dual-gene and unseen perturbations. Beyond predictive accuracy, CARD preferentially recovered perturbation-specific responses robust to systematic bias across cell-cycle phases and identified key regulators of disease-associated cellular transitions. CARD can also generalized from genetic perturbations to drug-induced transcriptional responses through drug-associated gene proxies. Together, these results establish CARD as a causally grounded and dynamic framework for generalizable intervention modelling, advancing virtual-cell models towards more reliable prediction of cellular responses.

---

## 5. seqMAE: a sequence-based multiomics autoencoder reveals cellular transcription factor binding landscapes

bioRxiv · 预印本 · 2026-11-30 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：基于DNA序列的自编码器结合单细胞多组学推断TF结合，涉及序列到功能和表观特征表征。
- **任务与验证范围**：输入：DNA序列及单细胞多组学数据（TF的RNA表达与染色质可及性） → 输出：每个细胞及每个区域的数百个TF结合活性；研究物种/细胞体系：摘要未说明；验证范围：多个scMultiomics数据集，并使用bulk ChIP-seq跨基因组区域验证TF结合预测性能。
- **核心方法**：基于DNA序列的掩码自编码器，结合单细胞多组学特征重建并推断转录因子结合图谱。
- **主要发现与证据**：模型实现了对TF结合的准确重建，推断的TF活性可有效表征细胞状态；利用bulk ChIP-seq数据验证了其在跨基因组区域识别TF结合的高预测性能（摘要未提供具体数值与基线）。
- **可借鉴点（研究建议）**：seqMAE利用掩码自编码器从序列与多组学数据中提取TF预测特征，推测其特征重建与表征学习范式可借鉴用于我的增强子活性虚拟特征预测任务。
- **迁移边界**：原论文聚焦于TF结合预测及细胞状态表征，而我的任务关注游离型增强子活性及预训练模型padding影响；seqMAE在跨基因组区域上的泛化表现不能直接等同于其在跨细胞类型或增强子活性预测任务上的泛化能力。
- **阅读时核实**：seqMAE在处理变长DNA序列输入时具体采用了何种padding或截断策略，该策略是否对模型捕捉TF结合位点或下游预测性能产生影响？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.29.769941v1) · [DOI](https://doi.org/10.64898/2026.11.29.769941)

作者：Cai, F., Huang, Y.
来源标注的末位/通讯作者：Yuanhua Huang
机构：The University of Hong Kong

### 英文摘要

Single-cell multi-omics (scMultiomics) technologies with paired transcriptome and chromatin accessibility bring great promise to identify the master regulators of cellular differentiation or disease occurrence. However, existing methods for inferring cellular activity landscapes of transcription factors (TF) are hindered by the high data sparsity and incompleteness of annotated sequence motifs. Here, we introduce seqMAE, a DNA sequence-based deep learning method that utilizes TF's RNAs and chromatin accessibility in scMultiomics to decode the binding of hundreds of TFs in each cell and each region. After achieving accurate reconstruction, we derived multiple TF-predictive features and demonstrated that the inferred TF activities can effectively represent cellular states in multiple scMultiomics datasets. With bulk ChIP-seq data, we further validated the high prediction performance of our sequence model in identifying TF bindings across genomic regions, demonstrating its ability to capture TF binding patterns. Overall, our model may contribute to regulatory analysis for broad biological systems.

---

## 6. Machine learning applications to predict functional non-coding regions in non-model species

bioRxiv · 预印本 · 2026-11-30 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：使用机器学习模型预测非模式物种的功能性非编码区（增强子），涉及跨物种泛化和增强子预测。
- **任务与验证范围**：输入：模式物种基因组序列 → 输出：非模式物种全基因组功能非编码区（启动子/增强子）预测及变异注释；研究物种/细胞体系：模式物种训练并跨物种迁移（含猎豹），摘要未说明具体细胞类型体系；验证范围：种内与跨物种预测性能比较，并在猎豹群体中应用。
- **核心方法**：基于模式物种公开数据训练CNN等机器学习模型，利用迁移学习在无物种特异性数据的非模式物种中预测功能非编码区。
- **主要发现与证据**：跨物种预测的precision-recall表现与种内预测相当；非编码基因组存在严重的类别不平衡问题，结合序列保守性和转录因子结合基序可有效提升真阳性优先级；迁移学习成功在猎豹中识别出与生育相关基因的潜在有害非编码变异。
- **可借鉴点（研究建议）**：论文对类别不平衡问题的处理及跨物种迁移评估框架，可为我评估预训练基因组学模型跨细胞类型泛化能力及padding策略影响时提供参考。
- **迁移边界**：原论文聚焦跨物种的泛功能非编码区注释，未涉及细胞类型特异性或padding策略评估；跨物种泛化能力不能直接等同于跨细胞类型泛化，且其模型输入处理方式与我的虚拟表观遗传特征及padding研究存在任务边界。
- **阅读时核实**：论文在处理输入序列时是否采用了固定长度的padding策略，以及不同序列长度或padding方式对跨物种预测性能的具体影响？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.27.767885v1) · [DOI](https://doi.org/10.64898/2026.11.27.767885)

作者：Peers, J. A., Nash, W. J., Speak, S. A. et al. (9 authors)
来源标注的末位/通讯作者：Wilfried Haerty
机构：Earlham Institute

### 英文摘要

The non-coding genome harbours a wealth of variation associated with diseases and key adaptive traits, but because non-coding variation is difficult to annotate, it is often overlooked in non-model species. Experimental identification of functional non-coding elements, such as promoters and enhancers, is costly and difficult to scale to wild populations. Meanwhile, comparative genomics approaches rely strictly on sequence conservation, which may overlook species-specific patterns. Machine learning (ML) techniques, such as convolutional neural networks, show potential for annotating the non-coding genome, but using such models to make predictions in non-model species has not been thoroughly tested. Here, we use publicly available data from model species to train, evaluate, and benchmark multiple models to predict genome-wide functional non-coding regions, comparing their performance within and across species. We find comparable precision-recall for cross-species predictions of functional non-coding regions. We highlight the issue of class imbalance in the non-coding genome, demonstrating that sequence conservation and transcription factor binding motifs can prioritise true positive results. We apply this approach to the cheetah (Acinonyx jubatus), a species with a long-term low effective population size, to identify putatively deleterious non-coding variants across wild and ex situ cheetah populations, including variants potentially associated with fertility-related genes previously shown to harbour deleterious coding variants. Our findings show the potential of transfer learning to annotate non-coding genomes in non-model species without species-specific experimental data. We identify class imbalance as a key priority for developing future cross-species ML models.

---

## 7. KiPERT predicts responses to single- and double-gene perturbations and transfers perturbation effects across cell lines

bioRxiv · 预印本 · 2026-11-30 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：预测单/双基因扰动的转录响应并跨细胞系迁移扰动效应，直接关联single-cell perturbation与跨细胞类型泛化问题。
- **任务与验证范围**：输入：单/双基因扰动数据及对照细胞分布；输出：未见扰动的平均表达变化。研究体系：Perturb-seq数据集及小鼠体内心脏重编程数据集。验证范围：跨细胞系及跨批次验证。
- **核心方法**：结合生物相似性核与核回归预测扰动效应，并利用最优传输在对照细胞分布间转换扰动效应以实现跨细胞系迁移。
- **主要发现与证据**：在多个Perturb-seq数据集中，KiPERT在扰动区分、响应方向预测和差异表达基因识别上优于其他测试方法；在小鼠心脏重编程数据集中，将转录响应估计的均方误差相对样本均值降低了40%，并跨批次捕获了已知的心脏基因上调。
- **可借鉴点（研究建议）**：利用最优传输对齐不同细胞类型的对照分布以实现效应迁移，可能为跨细胞类型增强子活性预测中的细胞类型特异性校正提供方法参考。
- **迁移边界**：原论文处理的是基因扰动后的转录组响应预测，跨细胞迁移依赖对照分布对齐；我的任务是DNA序列到增强子活性的映射，输入模态和预测目标不同，最优传输方法能否直接用于序列模型或虚拟表观遗传特征的跨细胞类型迁移需谨慎评估。
- **阅读时核实**：KiPERT中使用的最优传输在跨细胞系迁移时，对对照样本的数量和质量是否有严格要求？在分布差异极大的细胞类型间是否依然有效？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.19.767987v1) · [DOI](https://doi.org/10.64898/2026.11.19.767987)

作者：Liang, Q., Wang, Y., Lyu, Q. R.
来源标注的末位/通讯作者：Qing Rex Lyu
机构：Chongqing University

### 英文摘要

Distinguishing transcriptional responses to genetic perturbations is essential for understanding gene function. However, models may reproduce shared expression changes while missing perturbation-specific and context-dependent responses. Here we present KiPERT (Knowledge-informed Perturbation Effect Regression and Transfer), which combines biological similarity kernels with kernel regression to predict mean expression changes for unseen single-and double-gene perturbations. For prediction across cell lines, KiPERT transforms perturbation effects in training cell lines using optimal transport between control cell distributions, requiring only controls from the new cell line. Across evaluated Perturb-seq datasets, KiPERT improved average performance over tested methods in perturbation discrimination, prediction of response direction and identification of differentially expressed genes. In an in vivo mouse cardiac reprogramming dataset, KiPERT reduced mean squared error in cardiac transcriptional response estimates by 40% relative to sample means and captured the known upregulation of cardiac genes following Calr knockdown across batches.

---

## 8. Case-enriched rare variants in Alzheimer's disease show higher predicted regulatory impact.

Cell reports · 期刊文献 · 2026-11-30 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：应用AlphaGenome模型预测罕见变异的调控效应，属于S2F模型的应用与验证。
- **任务与验证范围**：输入：AD相关基因的罕见变异序列 → 输出：预测的调控效应评分；研究物种：人类；细胞体系：摘要未说明；验证范围：跨队列（ADSP R4与R5），是否跨细胞类型摘要未说明
- **核心方法**：基于AlphaGenome序列到功能深度学习模型预测罕见变异的调控效应
- **主要发现与证据**：高预测影响变异在病例中更富集（OR=1.37 [1.22-1.53]），但单变异效应量小（Cohen's d ≤ 0.083）且对基因内聚类不稳健，表现为群体水平分布变化而非变异水平分类器；信号在独立R5队列中方向一致
- **可借鉴点（研究建议）**：可借鉴其对预训练模型预测评分的统计验证策略（如与随机基因集对比、跨队列验证），用于评估虚拟表观遗传特征在增强子活性预测中的可靠性
- **迁移边界**：原论文任务为变异效应预测与疾病关联分析，我的任务为DNA序列/增强子活性预测及padding影响评估，不能将群体水平的分布变化结论直接迁移到单序列或增强子活性预测任务上
- **阅读时核实**：AlphaGenome在处理输入序列时采用了何种padding策略，该策略是否对变异预测评分产生系统性影响？

[原文](https://pubmed.ncbi.nlm.nih.gov/43109555/) · [DOI](https://doi.org/10.1016/j.celrep.2026.118374)

作者：Taeho Jo, Li-San Wang, Li Shen, Paul M Thompson, Yunlong Liu, Kwangsik Nho, Andrew J Saykin
来源标注的末位/通讯作者：Andrew J Saykin
机构：Center for Neuroimaging, Department of Radiology and Imaging Sciences, Indiana University School of Medicine, Indianapolis, IN 46202, USA; Indiana Alzheimer's Disease Research Center, Indiana University School of Medicine, Indianapolis, IN 46202, USA; Department of Medical and Molecular Genetics, Indiana University School of Medicine, Indianapolis, IN 46202, USA; Stark Neurosciences Research Institute, Indiana University School of Medicine, Indianapolis, IN 46202, USA. Electronic address:

### 英文摘要

Rare variants contribute to Alzheimer's disease (AD) risk, but their regulatory impact remains unresolved. Using AlphaGenome, a sequence-to-function deep learning model, we predicted regulatory effects for 9,943 rare variants in 85 AD-associated genes from 24,595 Alzheimer's Disease Sequencing Project (ADSP R4) participants. Variants with high predicted impact were more often case-enriched than low-impact variants (RNA-seq interaction ratio: 1.087, equivalent OR: 1.37 [1.22-1.53]); CAGE and ChIP-histone agreed in direction; DNase did not survive multiple-testing correction. Per-variant effect sizes were small (Cohen's d ≤ 0.083), and significance was not robust to within-gene clustering, indicating a population-level distributional shift rather than a variant-level classifier. Against 1,000 size-matched random gene sets, the four modalities ranked at the 83rd-97th percentiles; only ChIP-histone was nominally significant (p = 0.032). The signal was direction-consistent in an independent R5 cohort (N = 11,545). These results support cautious, context-aware use of predicted regulatory scores in interpreting rare non-coding variants.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-11-28 00:00, 2026-12-01 00:00) UTC；抓取 biorxiv 128/pubmed 35 → 粗筛 42 篇 → LLM 选中 8 篇
