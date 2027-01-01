# Paper Scout 日报 2027-01-01

共推荐 **10** 篇论文。

## 1. FishNALM: A Family of DNA Language Models for Economically Important Fish Genomics

bioRxiv · 预印本 · 2026-12-31 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：鱼类 DNA 基础模型及其染色质特征预测基准直接相关于 sequence-to-function，但启动子的上下文长度评估并未隔离 padding 策略的影响。
- **任务与验证范围**：鱼类 DNA 序列 → 染色质特征、转录因子结合位点、启动子和剪接位点预测；变异序列 → 零样本变异排序。预训练语料来自 8 种核心鲤科鱼类和 20 种多样鱼类的基因组；在 FishGUE 的 17 项任务和真实群体变异数据上评估。摘要报告了剪接位点预测的跨物种验证；具体细胞体系及是否跨细胞类型验证，摘要未说明。
- **核心方法**：在鱼类基因组上预训练谱系特异的 DNA 语言模型，并将其用于下游功能预测和零样本变异排序。
- **主要发现与证据**：FishNALM 整体表现最佳或具竞争力，其中 FishNALM-8L 的平均 MCC 为 0.853；具体对照模型及其分数摘要未说明。模型在染色质相关任务上表现较强，启动子预测在不同上下文长度下较稳健，剪接位点预测表现出跨物种泛化能力。
- **可借鉴点（研究建议）**：建议借鉴其上下文长度评估思路，在增强子活性预测中分别改变真实侧翼序列长度和填充（padding）设置，以区分两者对预测的影响。
- **迁移边界**：鱼类染色质特征预测不等同于利用虚拟表观遗传特征预测游离型增强子活性；剪接位点的跨物种结果不能外推为增强子活性的跨细胞类型泛化，启动子预测对上下文长度的稳健性也不能视为对填充不敏感。
- **阅读时核实**：启动子上下文长度实验是通过改变真实侧翼序列还是改变填充长度构造输入的，实验设计能否区分这两种影响？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.30.777456v1) · [DOI](https://doi.org/10.64898/2026.12.30.777456)

作者：Wang, B., Cao, Z., Fang, Q. et al. (10 authors)
来源标注的末位/通讯作者：Mijuan Shi
机构：Institute of Hydrobiology Chinese Academy of Sciences

### 英文摘要

With the rapid growth of fish genomic resources, deciphering regulatory information and identifying functional variants from DNA sequences has become a central challenge in fish functional genomics. However, lineage-specific foundation models for fish genomes are still lacking. Here, we present FishNALM, a family of DNA foundation language models pretrained on genomes from 8 core cyprinid species and 20 diverse fish species. We further established FishGUE, a fish genomics benchmark comprising 17 tasks covering chromatin features, transcription factor binding sites, promoter identification and splice-site recognition. FishNALM showed the best or highly competitive overall performance, with FishNALM-8L reaching an average MCC of 0.853. Further analyses showed particularly strong performance on chromatin-related regulatory tasks, robust promoter prediction across different context lengths and good cross-species generalization in splice-site prediction. Embedding, attention and attribution analyses indicated that FishNALM learned biologically relevant representations of functional regions and element-specific internal response patterns. In zero-shot analyses, FishNALM captured sequence signals associated with mutational consequences and prioritized low-frequency variants in real population data. Together, FishNALM provides a lineage-specific foundation-model framework for molecular phenotype prediction and functional variant interpretation in fish genomes. Pretrained models are publicly available on Hugging Face, together with an online prediction platform.

---

## 2. RIPPLE predicts single-cell perturbation responses and infers molecular targets through regulatory networks

bioRxiv · 预印本 · 2026-12-31 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：RIPPLE 直接针对单细胞扰动响应预测，并评估不同细胞背景下的响应差异及未见遗传扰动组合的泛化。
- **任务与验证范围**：已注释的扰动靶点和对照细胞表达谱 → 单细胞扰动后的转录响应；也可由观测响应反向排序候选靶点。药物任务在 Sci-Plex3 和 Tahoe-100M 上评估，另验证了留出的遗传扰动组合和细胞因子。物种和具体细胞类型摘要未说明；结果覆盖不同细胞背景，但是否在训练中完全未见的细胞类型上测试，摘要未说明。
- **核心方法**：用生成模型学习依赖细胞背景的基因调控网络边权变化，并将预测网络作为表达生成的可微软约束；反向推断时冻结模型参数，仅优化候选靶点输入。
- **主要发现与证据**：模型在 Sci-Plex3 和 Tahoe-100M 上改善了药物响应预测，能重现不同细胞背景间的响应差异，并探索性地检索了已注释的药物靶点。对留出的遗传扰动组合，模型优于加性基线；以受体基因为靶点，也能预测留出细胞因子的响应。
- **可借鉴点（研究建议）**：可在我的增强子活性预测中比较将虚拟表观遗传特征作为输入与将其作为辅助软约束的效果，并用留出细胞类型的评估检验增益；这是待验证的建议。
- **迁移边界**：原任务依赖靶点注释和对照细胞表达谱，预测的是扰动后的转录响应，而不是从 DNA 序列预测游离型增强子活性。可借鉴的是软约束设计；摘要不能为跨细胞类型的增强子活性泛化或 padding 效应提供证据。
- **阅读时核实**：药物响应评估中的测试细胞背景是否在训练中完全留出，还是仅留出了已见细胞背景中的药物–细胞组合？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.28.777149v1) · [DOI](https://doi.org/10.64898/2026.12.28.777149)

作者：Wu, Y., Li, L.
来源标注的末位/通讯作者：Limin Li
机构：Xi'an Jiaotong University

### 英文摘要

Single-cell perturbation screens have advanced our understanding of how cells respond to genetic perturbations, drugs and extracellular signals. However, predicting transcriptional responses to untested perturbations across cellular contexts remains challenging. A key question is how to use the regulatory relationships encoded by gene regulatory networks (GRNs) to improve these predictions. Here we introduce RIPPLE, a generative framework that uses predicted regulatory changes to guide transcriptional response prediction. Given annotated targets and control-cell profiles, RIPPLE learns context-dependent changes to GRN edge weights and incorporates the predicted network as a differentiable soft constraint on expression generation. This design balances data-driven response prediction with regulatory consistency. The trained model can also be used in reverse: its parameters are frozen while candidate target inputs are optimized to explain observed responses. Evaluations on Sci-Plex3 and Tahoe-100M demonstrated improved drug-response prediction and recovery of response differences across cellular backgrounds, alongside exploratory retrieval of annotated drug targets. RIPPLE also improved response prediction for held-out combinations of genetic perturbations relative to an additive baseline. Using receptor genes as targets, RIPPLE also predicted responses to held-out cytokines. RIPPLE supports prediction of unmeasured responses to target-annotated perturbations and prioritization of candidate molecular targets for experimental investigation.

---

## 3. Action-conditioned cell state transitions for generalisable perturbation prediction with ALTeR

bioRxiv · 预印本 · 2026-12-31 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：ALTeR 直接契合虚拟细胞与扰动响应预测兴趣，其同时留出细胞系和扰动的评估也可为跨细胞类型泛化实验提供参考。
- **任务与验证范围**：细胞群体的基线状态与遗传或药物扰动 → 扰动后的基因表达响应。体系包括人乳腺癌细胞系 MCF-7 和 T-47D，完整物种与细胞系范围摘要未说明。评估同时留出细胞系和扰动，覆盖未见细胞系，但是否跨更广义的细胞类型验证，摘要未说明。
- **核心方法**：ALTeR 是一个以扰动为条件的单步潜空间转移模型，通过 JEPA 式嵌入对齐学习共享的细胞状态预测，并将其与按基因分别加权的检索实验响应相结合。
- **主要发现与证据**：在同时留出细胞系和扰动的评估中，模型捕捉到遗传扰动后基因表达程序的协同变化，药物响应基因排序的平均精确率均值为 0.564；在一项留出遗传研究的事后分析中，模型排名前四分之一的靶点对跨细胞系效应差异最大的靶点呈 2.27 倍富集。虚拟筛选将 4EGI-1 在两种乳腺癌细胞系中均排为 81 种化合物之首，摘要未报告对此排序的实验验证。
- **可借鉴点（研究建议）**：可尝试将共享的序列表示与检索到的细胞背景特征结合，并以留出细胞类型的评估检验虚拟表观遗传特征是否能改善游离型增强子活性预测；这是迁移建议，不是论文结论。
- **迁移边界**：原论文预测的是给定基线细胞状态和扰动后的表达响应，而非从 DNA 序列预测游离型增强子活性；未见细胞系上的结果不能证明跨细胞类型的增强子预测能力，也不能说明预训练模型的填充效应。
- **阅读时核实**：在同时留出细胞系和扰动的评估中，检索库是否也排除了涉及任一留出细胞系或留出扰动的实验记录？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.31.777672v1) · [DOI](https://doi.org/10.64898/2026.12.31.777672)

作者：Qian, C., Gao, Z., Lv, W., Du, J., Wang, J., Li, K., Fang, C.
来源标注的末位/通讯作者：Kai Li
机构：The First Affiliated Hospital of China Medical University, Department of Surgical Oncology, Shenyang, China

### 英文摘要

Predicting cellular responses beyond experimentally measured conditions remains a central challenge for virtual cell modelling. We developed Action-conditioned Latent Transitions enhanced by Retrieval (ALTeR), a one-step world model that predicts how perturbations alter a cell population's basal state. ALTeR combines a shared cell-state prediction learned through JEPA-style embedding alignment with retrieved experimental responses weighted separately for each gene. With both cell lines and perturbations held out, ALTeR captured coordinated changes in gene programmes following genetic perturbations and ranked drug-responsive genes with a mean average precision of 0.564. In a post hoc analysis of a held-out genetic study, ALTeR's top quartile was enriched 2.27-fold for targets whose effects varied most across cell lines. We screened virtual cells for suppressors of a five-gene proliferation programme observed in breast tumours during endocrine therapy. Combined drug and target-gene predictions ranked 4EGI-1 first among 81 compounds in both MCF-7 and T-47D cells.

---

## 4. Cleo: Reconstruction of enhancer-based gene regulatory networks from multi-sample single-cell multiomics data augmented by prior knowledge

bioRxiv · 预印本 · 2026-12-31 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：Cleo 从多样本单细胞多组学重建增强子调控网络，可为跨细胞类型预测提供候选调控特征，但不直接预测游离载体中的增强子活性。
- **任务与验证范围**：多样本单细胞多组学数据与转录因子结合、增强子–启动子接触先验 → 连接转录因子、增强子与靶基因的调控网络。应用体系为人类健康供者和2型糖尿病患者的单核细胞与胰岛β细胞。摘要报告了两类细胞中的应用，但未说明是否进行了跨细胞类型训练与验证，也未说明是否有独立实验验证。
- **核心方法**：采用改进的图岭估计重建调控网络，将转录因子结合和增强子–启动子接触作为机制先验，并整合重复样本及不同时间点的信息。
- **主要发现与证据**：人类单细胞多组学案例展示了该方法解析刺激响应、识别疾病状态间的调控连接差异及辅助解释全基因组关联研究信号的潜力；摘要未报告定量性能、比较基线或实验验证结果。
- **可借鉴点（研究建议）**：可借鉴其将机制先验与多样本观测分开建模的思路，在自己的增强子活性预测中通过消融检验虚拟表观遗传特征在序列输入之外是否提供增量信息；这不是论文已验证的结论。
- **迁移边界**：原论文利用实测单细胞多组学推断内源调控网络，输出是调控连接，而非由DNA序列预测游离型增强子活性；它也未评估预训练基因组模型的填充效应，在两种细胞中的应用不等于证明跨细胞类型泛化。
- **阅读时核实**：原文是否在相同数据上比较了有无机制先验的网络重建结果，并用未参与构建先验的独立证据评估推断的增强子–靶基因连边？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.30.777461v1) · [DOI](https://doi.org/10.64898/2026.12.30.777461)

作者：Acharya, S., Masaki, N., Koturan, S., Skene, N., Malysheva, V., Spivakov, M.
来源标注的末位/通讯作者：Mikhail Spivakov
机构：MRC Laboratory of Medical Sciences, Imperial College, London, UK

### 英文摘要

Enhancer-based gene regulatory networks (eGRNs) enable formally representing and interrogating regulatory relationships among enhancers, transcription factors (TFs) recruited to them and their target genes. We present Cleo, a framework for eGRN reconstruction from single-cell multi-omics data based on modified graphical ridge. Cleo incorporates mechanistic prior knowledge of TF binding and enhancer-promoter contacts and integrates information across multiple samples, including replicates and time points. Cleo is implemented as an automated Snakemake pipeline, enabling a streamlined, user-friendly and reproducible integrated analysis. We apply Cleo to multi-omics data from human monocytes and beta-cells isolated from healthy donors and type 2 diabetes patients, demonstrating its potential to provide insights into stimulus response, highlight differences in regulatory wiring between disease states and support GWAS interpretation.

---

## 5. GeneLACE predicts inter-individual expression variation at held-out genes by modeling local linkage disequilibrium

bioRxiv · 预印本 · 2026-12-31 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：将个体序列表征和调控注释用于预测未见基因的个体间表达差异，是高度相关的调控序列功能预测工作，但检验的是跨基因而非跨细胞类型泛化。
- **任务与验证范围**：个体 DNA 序列嵌入、局部连锁不平衡与调控注释 → 训练未见基因的个体间表达差异；研究对象为人类 GEUVADIS 和 MAGE 队列，具体细胞体系摘要未说明；验证覆盖留出基因及独立队列，是否跨细胞类型摘要未说明。
- **核心方法**：GeneLACE 融合个体序列嵌入、局部连锁不平衡和调控注释，学习一套跨基因共享的顺式变异加权规则。
- **主要发现与证据**：在按遗传可预测性筛选的基因上，GeneLACE 在 GEUVADIS 中优于 6 个基于序列的模型，并在独立的 MAGE 队列中保持优势；摘要未报告具体性能指标或提升幅度。
- **可借鉴点（研究建议）**：可借鉴其留出整组预测对象的评估思路，在我的研究中按增强子位点分组划分数据，再检验虚拟表观遗传特征是否能改善未见位点的活性预测。
- **迁移边界**：原任务预测个体间基因表达差异，局部连锁不平衡描述群体中的变异相关性，不能直接等同于游离型增强子活性预测中的序列特征；留出基因和跨队列验证不等于跨细胞类型泛化，摘要也未评估预训练模型的 padding 效应。
- **阅读时核实**：用于筛选分析基因的遗传可预测性是用哪批样本估计的，是否使用了留出基因在测试样本中的表达数据？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.30.777298v1) · [DOI](https://doi.org/10.64898/2026.12.30.777298)

作者：Hu, Z., Hong, J., Dai, L., Wang, S., Zhou, D., Cao, C.
来源标注的末位/通讯作者：Chuan Cao
机构：Zhongguancun Academy

### 英文摘要

Predicting inter-individual variation in gene expression remains challenging for genes not seen during training. We introduce GeneLACE, which combines personal sequence embeddings, local linkage disequilibrium (LD) and regulatory annotations to learn a shared rule for weighting cis variants across genes. On genes selected for genetic predictability, GeneLACE outperformed six sequence-based models in GEUVADIS and retained this advantage in an independent cohort, MAGE. Our results suggest that accounting for local LD can improve the ability of sequence-based models to predict expression variation at previously unseen genes.

---

## 6. How phylogeny shapes what a DNA language model learns about coding sequence syntax in fungi

bioRxiv · 预印本 · 2026-12-30 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：通过改变 GPN 微调数据的系统发育覆盖范围，本文直接检验了 DNA 语言模型在未见物种上的泛化，但关注的是编码和剪接语法而非增强子或 padding。
- **任务与验证范围**：真菌基因组 DNA 序列上下文 → 碱基预测置信度与序列嵌入；研究范围涵盖多个真菌谱系，包括酿酒酵母；验证比较训练中见过与未见物种的不同功能区域，属于跨物种评估，细胞体系及是否开展跨细胞类型验证摘要未说明。
- **核心方法**：分别用 4 套系统发育覆盖范围从单一纲到整个真菌界的数据微调小型 DNA 语言模型 GPN，并按功能区域比较不同模型的碱基预测置信度和嵌入空间结构。
- **主要发现与证据**：系统发育覆盖范围对大多数区域的预测置信度影响有限，但在起始密码子和剪接位点，向未见物种泛化明显依赖训练集中是否有近缘物种；酿酒酵母的起始密码子仅在训练包含其他酵母亚门基因组时得到高置信度预测。各模型的嵌入空间组织相似，表明覆盖范围的影响更多体现在模型捕获了哪些谱系特异特征。
- **可借鉴点（研究建议）**：对我的研究，可借鉴按功能区域和训练数据覆盖情况分层评估的思路，检验整体指标是否掩盖了特定增强子子集上对填充策略的敏感性；这不是论文已验证的结论。
- **迁移边界**：原论文评估真菌 DNA 语言模型的碱基预测与表征，不涉及以虚拟表观遗传特征预测游离型增强子活性，也未检验填充效应；跨物种的序列泛化结果不能作为跨细胞类型活性预测的证据。
- **阅读时核实**：比较 4 套微调数据时，作者如何控制训练数据量，以区分近缘物种覆盖的影响与数据规模的影响？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.23.776366v1) · [DOI](https://doi.org/10.64898/2026.12.23.776366)

作者：Glad, H., Feurtey, A., Baril, T., Croll, D.
来源标注的末位/通讯作者：Daniel Croll
机构：University of Neuchatel

### 英文摘要

DNA language models learn to predict nucleotides from surrounding context and can capture complex genomic features without prior annotation. However, it remains unclear how the evolutionary composition of training data shapes what these models learn and how well they generalize, especially to understudied lineages. Using fungi as a test case, we fine-tuned a compact DNA language model (GPN) on four datasets spanning phylogenetic scopes from a single class to the entire kingdom, and compared prediction confidence and embedding spaces across functional genomic regions in seen and unseen species. Phylogenetic scope had little effect on prediction confidence in most regions, but a pronounced effect at start codons and splice sites, where generalization depended critically on having closely related species in the training data. Notably, start codons of Saccharomyces cerevisiae were confidently predicted only by models trained with other Saccharomycotina genomes. In contrast, embedding spaces were similarly organized across models, suggesting that scope influences which lineage-specific features are captured rather than the nature of learned features. Generalization patterns thus provide insight into the conservation and divergence of syntactic features across fungi. Training data lacking a target lineage may bias variant effect predictions at functionally critical loci in non-model organisms.

---

## 7. AlphaGenome-Predicted Molecular Sensitivity Characterizes Human Gene Architecture Beyond Sequence Composition and Evolutionary Conservation

bioRxiv · 预印本 · 2026-12-31 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：本文直接使用 AlphaGenome 的调控变异效应预测，检验其在序列组成和进化保守性之外提供的功能信息，但主要分析基因结构而非增强子活性。
- **任务与验证范围**：人类基因组序列及其单核苷酸替换 → 逐位点的预测分子敏感性，用于表征基因功能区段。分析覆盖698个蛋白编码基因、500个其他基因组区域及24,747,345个单核苷酸替换；通过匹配对照比较转录起始位点和剪接供体位点，并分析两个候选编码开放阅读框。具体细胞体系、是否跨细胞类型及是否开展独立实验验证，摘要未说明。
- **核心方法**：采用饱和式单碱基计算扰动，将 AlphaGenome 对每个位点三种替代碱基预测的分子效应取均值，构建逐位点敏感性谱。
- **主要发现与证据**：与核苷酸和二核苷酸组成及进化保守性相近的对照位点相比，真实转录起始位点和剪接供体位点的预测敏感性更高，且在考虑预测转录活性后差异仍存在。两个候选开放阅读框呈现不同的敏感性和保守性特征，但这些证据不等同于蛋白编码功能的实验验证。
- **可借鉴点（研究建议）**：可在增强子活性预测中检验：由单碱基扰动得到的虚拟表观遗传敏感性特征，是否比未扰动序列的预测特征提供额外信息。
- **迁移边界**：原论文用预测扰动响应表征人类基因结构，并未预测游离型增强子的报告活性或测试填充策略；敏感性特征能否迁移到增强子任务、能否跨细胞类型泛化，以及是否受填充影响，均需独立验证。
- **阅读时核实**：逐位点敏感性在对三种替换取均值之前，是如何将各预测轨道上的变化转换为可比较的效应量的？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.30.777617v1) · [DOI](https://doi.org/10.64898/2026.12.30.777617)

作者：Qu, H.-Q., Hakonarson, H.
来源标注的末位/通讯作者：Hakon Hakonarson
机构：Children's Hospital of Philadelphia

### 英文摘要

We examined whether molecular sensitivity to nucleotide substitutions as predicted by AlphaGenome provides functional information about human genes beyond sequence composition and evolutionary conservation. In this study, molecular sensitivity at each nucleotide position was defined as the mean predicted molecular effect of the three alternative nucleotides. We analyzed 24,747,345 single-nucleotide substitutions in 698 protein-coding genes and 500 other genomic regions using regulatory molecular features from the AlphaGenome Atlas. Predicted molecular sensitivity varied systematically across functional compartments within genes. It distinguished authentic transcription start sites and splice donors from sites with comparable nucleotide and dinucleotide composition and evolutionary conservation. The greater molecular sensitivity at transcription start sites and splice donors persisted after accounting for predicted transcriptional activity. Evolutionary conservation further distinguished coding-frame organization. Using these genomic signatures, we characterized two putative coding ORFs proposed by Claude Conjectures. LINC03112 exhibited evolutionary constraints characteristic of protein-coding sequences and elevated chromatin contact sensitivity. LINC01278 showed prominent transcription-associated and chromatin accessibility sensitivity within its proposed coding sequence, with coding-position conservation exceeding that of most noncoding reference segments. Our findings establish AlphaGenome molecular sensitivity profiling as an additional source of functional information for characterizing human genes.

---

## 8. Harnessing AI to Build Virtual Cells

bioRxiv · 预印本 · 2026-12-31 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：VCHarness 直接切中虚拟细胞和扰动转录响应建模，但自动搜索的是预测模型与训练流程，未涉及增强子活性或表观特征预测。
- **任务与验证范围**：遗传或化学扰动 → 转录响应预测；研究物种和细胞体系：摘要未说明；验证覆盖多个扰动响应基准，是否使用未见细胞类型进行跨细胞类型验证：摘要未说明。
- **核心方法**：VCHarness 将代码智能体与多模态生物基础模型结合，通过迭代生成、评估和改进候选模型，自动搜索模型架构与训练流程。
- **主要发现与证据**：在多个扰动响应基准上，自动搜索得到的架构优于专家设计的方法，开发周期从数月缩短至数天。搜索还发现了与性能改善相关的非显而易见的架构模式；摘要未报告具体性能指标或改进幅度。
- **可借鉴点（研究建议）**：对你的研究，可借鉴其自动化候选评估流程，在固定数据划分和训练预算下比较不同虚拟表观遗传特征融合方式，并将填充（padding）策略作为独立实验变量；这是实验设计建议，并非论文已验证的结论。
- **迁移边界**：原论文预测扰动后的转录响应，而非从 DNA 序列预测游离型增强子活性；可迁移的是候选生成与评估流程，而不是架构优劣结论。摘要也未提供序列填充效应或跨细胞类型增强子预测泛化的证据。
- **阅读时核实**：用于比较自动搜索模型与专家基线的最终测试集，是否包含在候选模型训练和架构筛选阶段均未出现的细胞类型？

[原文](https://www.biorxiv.org/content/10.64898/2026.04.11.717183v1) · [DOI](https://doi.org/10.64898/2026.04.11.717183)

作者：Cheng, X., Li, P., Guo, H. et al. (10 authors)
来源标注的末位/通讯作者：Xingyi Cheng
机构：GenBio AI

### 英文摘要

A virtual cell is a world model of a cell: a computational system that predicts, simulates and programs cellular processes across modalities and scales. An important path toward this goal is to model how genetic and chemical perturbations give rise to transcriptional responses, a core capability for disease understanding and drug discovery. However, current approaches remain expert-intensive, relying on iterative manual model design, training and debugging over months. Here we present VCHarness, an autonomous AI system that constructs perturbation-response models by combining an AI coding agent with multimodal biological foundation models. The system explores large spaces of architectures and training pipelines with minimal human intervention, iteratively generating, evaluating and refining candidate models. Across multiple perturbation-response benchmarks, VCHarness identifies architectures that outperform expert-designed approaches while reducing development time from months to days. It further uncovers non-obvious architectural patterns associated with improved performance, indicating that automated search can extend beyond conventional design strategies. These results suggest a shift from manually engineered models toward autonomous systems for constructing components of virtual cell world models, enabling scalable and data-driven exploration of cellular systems.

---

## 9. Scaling laws predict how much biological information single-cell data can reveal

bioRxiv · 预印本 · 2026-12-30 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：单细胞信息恢复的标度律直接关联表征学习与虚拟细胞扰动预测，并为判断细胞数和测序深度是否限制模型表现提供依据。
- **任务与验证范围**：单细胞分子测量及其表征、细胞数和分子测量深度 → 生物信号的可恢复程度、恢复阈值与信息上限，并据此指导实验资源分配；应用涉及系统性红斑狼疮数据、扰动筛选及将细胞测量转换为文本的模型；具体物种、细胞类型及是否独立验证跨细胞类型泛化，摘要未说明。
- **核心方法**：以随机矩阵理论推导单细胞信号恢复的尺度定律，刻画信号强度、噪声、测量深度、样本量和批次效应的影响，并将框架扩展到表征学习和模型预训练。
- **主要发现与证据**：多种单细胞表征中的生物信号恢复随细胞数和分子测量深度规律变化；在预训练模型中，训练数据规模与测试数据质量共同影响信号恢复。拟合先导数据得到的尺度定律可指导狼疮相关信号恢复的成本优化；在扰动筛选中，按尺度定律分阶段分配固定细胞预算改善了虚拟细胞的响应预测，摘要未报告改善幅度或比较基线。
- **可借鉴点（研究建议）**：可借鉴其分离数据规模和测量质量的思路，在增强子活性预测中分别控制训练样本量、虚拟表观遗传特征质量和填充策略，检验各因素对预测性能的影响；这是实验设计建议，并非论文结论。
- **迁移边界**：原论文研究单细胞分子测量中的信号恢复，而非从DNA序列预测游离型增强子活性；分子测量深度也不等同于序列长度或填充比例，所推导的尺度定律不能直接套用，跨细胞类型迁移仍需独立验证。
- **阅读时核实**：由先导数据拟合的尺度定律，能否在未参与拟合的细胞数与测量深度组合上准确预测信号恢复水平？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.29.777451v1) · [DOI](https://doi.org/10.64898/2026.12.29.777451)

作者：Zhu, S., Hu, J., Gowri, G., Klein, A., Ma, R.
来源标注的末位/通讯作者：Rong Ma
机构：Department of Biostatistics, Harvard T.H. Chan School of Public Health

### 英文摘要

Single-cell technologies generate diverse molecular profiles across cell types, biological conditions, and perturbations, yet how much biological information is gained by collecting more data remains difficult to predict. Across diverse single-cell data representations that summarize variation among cells or genes, we observe systematic scaling of biological information recovery with cell number and molecular depth, but the rigorous theoretical foundations remain elusive. We introduce a unified framework based on Random Matrix Theory that derives a broad class of single-cell scaling laws and characterizes how factors such as signal strength, noise, molecular depth, sample size, and batch effects determine recovery thresholds and information ceilings. We further extend this framework to representation learning and AI pretraining, showing how training-data scale and test-data quality jointly shape information recovery, including in models that translate cellular measurements into text. Finally, we use scaling laws fitted to pilot data to identify combinations of cell number and sequencing depth that minimize experimental cost while meeting specified information requirements. Applied to systemic lupus erythematosus data, this approach guides experimental design for recovering disease-associated biological signals. In perturbation screens, our scaling laws guide sequential allocation of a fixed cell budget across perturbations, improving virtual-cell predictions of cellular responses. Together, these results provide a quantitative basis for predicting the biological information gained from additional experimental, sequencing, and pretraining resources.

---

## 10. Pathway-grouped attention replaces pretraining scale in a single-cell atlas of endometriosis

bioRxiv · 预印本 · 2026-12-31 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：通路先验与跨供体验证可启发表观组或虚拟细胞的表征评估，但本文主要解决疾病单细胞图谱的整合问题，不预测扰动响应或调控功能。
- **任务与验证范围**：单细胞基因表达 → 16 维细胞表征，用于评估供体效应去除与生物信号保留；研究体系为人类子宫内膜异位症单细胞图谱。验证覆盖公开研究中的 254 名供体、158 万个细胞；评估了排除同供体邻居后的一致性，但是否使用留出供体验证或跨细胞类型迁移验证，摘要未说明。
- **核心方法**：ELAJ 是一个含 190 万参数的条件变分自编码器，将基因组织为 44 个通路组，先做组内注意力、再做组间注意力，在不丢弃基因的情况下减少 97.6% 的注意力配对。
- **主要发现与证据**：排除同供体邻居后，常规一致性评估中的 44%–71% 邻居被剔除；ELAJ 在供体效应去除与生物信号保留两方面均优于 9 种对照方法，其中包括参数量最高约为其 50 倍的基础模型。消融分析显示，通路分组贡献了 19.8% 的疾病信号；尽管患者与对照可区分，所评估的 10 种表征均未区分手术分期所反映的疾病严重程度。
- **可借鉴点（研究建议）**：可在增强子活性预测中比较按生物学功能分组的虚拟表观遗传特征与不分组基线，并用留出细胞类型检验分组是否有助于迁移；这是待验证的设计建议。
- **迁移边界**：原论文学习的是单细胞表达表征，而非从 DNA 序列预测游离型增强子活性；通路分组和供体效应评估可作为设计参考，但其结果不能证明跨细胞类型的预测泛化，也不能说明预训练基因组模型对 padding 的敏感性。
- **阅读时核实**：比较 ELAJ 与各基线方法的跨供体一致性时，是否采用了相同的邻居搜索和同供体排除规则？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.19.775501v1) · [DOI](https://doi.org/10.64898/2026.12.19.775501)

作者：Waghmare, A., Sundar, S., Acharjee, A.
来源标注的末位/通讯作者：Animesh Acharjee
机构：University of Birmingham

### 英文摘要

Single cell foundation models typically require large-scale pretraining, yet limited donor numbers often constrain disease-specific atlases. Here, we present ELAJ, a 1.9-million-parameter conditional variational autoencoder that replaces scale-dependent pretraining with biologically informed inductive bias. ELAJ represents each cell through 44 pathway groups, applying attention first within and then across groups. This architecture reduces the number of attention pairs by 97.6% without discarding genes. We further introduce cross-donor agreement, a strategy that excludes same-donor neighbours, which account for 44 to 71% of conventional agreement. Evaluated across all publicly available single-cell studies of endometriosis, comprising 1.58 million cells from 254 donors, ELAJ traces a Pareto frontier between donor removal and biological signal retention, outperforming nine existing methods on both dimensions, including foundation models up to 50 times larger. Ablation analyses attribute 19.8% of the disease signal to pathway grouping and 13.1% of the cycle-phase signal to order statistics. Despite its compact 16-dimensional latent space, ELAJ captures biologically meaningful properties, including cell family, menstrual cycle day and serum progesterone. ELAJ also challenges two previously published claims while reproducing a third in a dataset containing three times as many donors. Although patients separate from controls, surgical disease severity does not separate in any of the ten representations evaluated. Together, these findings demonstrate that biologically informed architectural design can provide an efficient alternative to model scale for extracting robust biological structure from donor-limited single cell disease atlases.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-29 00:00, 2027-01-01 00:00) UTC；抓取 arxiv 31/biorxiv 191/pubmed 61 → 粗筛 32 篇 → LLM 选中 10 篇；arXiv 独立窗口 [2026-12-29 00:00, 2027-01-01 00:00) UTC


**本次 API 用量**　gpt-6.2-sol 输入 21,958 token（含缓存 0），输出 8,491 token，按标准短上下文价格估算 $0.1288（抵扣赠金前）。

[查看实际用量](https://platform.openai.com/usage) · [查看赠金余额](https://platform.openai.com/settings/organization/billing/credit-grants)
