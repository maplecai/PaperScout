# Paper Scout 日报 2026-12-03

共推荐 **8** 篇论文。

## 1. Expanding the lexicon of composite elements in the gene regulatory code.

Nature · 期刊文献 · 2026-12-02 · 相关性 9/10

**研究关联：当前课题直接相关**

- **为什么值得看**：GRACE深度学习模型基于MPRA数据训练，学习复合调控元件(CE)的词汇表并预测变异和构型依赖的增强子活性，直接关联sequence-to-function和细胞类型特异性增强子活性预测。
- **任务与验证范围**：输入：DNA序列（含转录因子复合元件） → 输出：转录活性及变异活性预测；研究物种/细胞体系：后生动物（具体物种摘要未说明），具有细胞类型特异性；验证范围：跨细胞类型，并预测未在实验设计中包含的变体和构型
- **核心方法**：结合计算发现（CEseek）与大规模并行报告分析（MPRA），训练深度学习模型（GRACE）在单核苷酸分辨率上进行序列到功能的预测。
- **主要发现与证据**：复合元件（CEs）构成了广泛的、细胞类型特异性的基因调控高级词典；GRACE模型能学习该词典并预测未包含在实验设计中的变体和构型活性；与基于其他模态的模型比较显示在CE词典内存在收敛性，并能区分单个motif对转录和染色质可及性的贡献。
- **可借鉴点（研究建议）**：GRACE模型在单核苷酸分辨率上学习复合元件空间构型并预测变体活性的范式，可推测为研究DNA序列特征（如padding或虚拟表观遗传特征）如何影响增强子活性预测提供模型架构参考。
- **迁移边界**：原论文基于MPRA数据训练模型预测转录活性，而我的研究关注游离型增强子活性及预训练模型的padding影响；原论文未直接涉及虚拟表观遗传特征或padding策略，其跨细胞类型泛化能力需在原文中核实，不能直接假定其适用于我的任务。
- **阅读时核实**：GRACE模型在处理不同长度的输入序列时是否采用了padding策略，以及该策略是否影响了模型对复合元件空间构型（stereospecific configurations）的捕捉？

[原文](https://pubmed.ncbi.nlm.nih.gov/43127049/) · [DOI](https://doi.org/10.1038/s41586-026-11356-z)

作者：Jingyu Fan, Virendra K Chaudhri, Deepa Bisht et al. (16 authors)
来源标注的末位/通讯作者：Harinder Singh
机构：Center for Systems Immunology, University of Pittsburgh, Pittsburgh, PA, USA

### 英文摘要

Cis-regulatory sequences in metazoan genomes contain elaborate combinations of transcription factor (TF) motifs, and DNA binding by sequence-specific TFs initiates the decoding of regulatory information to enable control of gene expression1-5. Simple TF motifs have been extensively catalogued3,6, yet promoters and enhancers contain context-dependent motif combinations whose regulatory syntax remains challenging to decipher2,5. Stereospecific arrangements of simple motifs constitute composite elements (CEs) that enhance DNA-protein interaction specificity and enable combinatorial regulatory logic7-12, but their prevalence and functional diversity remain underexplored12,13. Here, by integrating genome-scale computational discovery (CEseek) with customized massively parallel reporter assays14, we show that CEs comprise an extensive, cell-type-specific higher-order lexicon of the gene regulatory code, including activating, repressing and configuration-dependent elements corroborated by coincident and/or cooperative TF binding in vivo and in vitro. A deep learning model, genome regulatory analysis of simple and composite transcriptional elements (GRACE), trained on massively parallel reporter assay data at single-nucleotide resolution, learns the CE lexicon and predicts activities of variants and alternative stereospecific CE configurations that were not included in the experimental design. Comparative analysis with other sequence-to-function models trained on orthogonal modalities15,16 demonstrates convergence within the CE lexicon while resolving how individual motifs contribute to transcription versus chromatin accessibility. The expanded lexicon enables CE-aware predictions and mechanistic interpretation of disease-associated non-coding variants, moving regulatory annotation beyond isolated motifs towards a higher-order grammar of gene regulation.

---

## 2. Benchmarking sequence-to-function models across regulatory genomics tasks and biological contexts

bioRxiv · 预印本 · 2026-12-02 · 相关性 9/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统benchmark了ChromBPNet、Enformer、AlphaGenome等六个sequence-to-function模型在染色质可及性、组蛋白修饰、变异效应等调控基因组学任务上的表现，直接命中我对基因组基础模型评估的研究兴趣。
- **任务与验证范围**：输入：DNA序列 → 输出：染色质可及性、组蛋白修饰、TF motif识别、调控语法及变异效应预测；研究物种摘要未说明；验证范围跨细胞类型，包含细胞系及急性髓系白血病(AML)患者样本的零样本评估
- **核心方法**：对六种主流序列到功能预训练模型进行跨任务与跨生物学背景的系统性基准测试与比较分析。
- **主要发现与证据**：模型表现呈任务依赖性：大上下文模型更擅长捕获远端信号，高分辨率模型更擅长解析motif碱基；在AML患者样本的零样本评估中，细胞系中表现相当的模型出现分化（AlphaGenome擅长效应检测，Enigma擅长方向和大小）；预测失败多与低motif密度和弱实验信号相关。
- **可借鉴点（研究建议）**：大上下文与高分辨率模型在远端和近端信号捕获上的差异，提示在我的padding研究中可探究不同序列填充或截断策略如何影响增强子局部与远端调控特征的提取。
- **迁移边界**：原论文聚焦于多任务整体基准测试及AML样本的变异效应零样本评估，其结论不能直接等同于预训练模型在游离型增强子活性预测任务上的跨细胞类型泛化能力，且未直接涉及padding策略的消融研究。
- **阅读时核实**：在基准测试中，不同模型（尤其是大上下文与高分辨率模型）的输入序列长度和padding/截断处理方式是如何标准化的？这是否会引入比较偏差？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.02.770709v1) · [DOI](https://doi.org/10.64898/2026.12.02.770709)

作者：Cao, X., Xiang, Z., Cao, L., Yang, Y., Yuan, J.
来源标注的末位/通讯作者：Jiapei Yuan
机构：Peking Union Medical College

### 英文摘要

Sequence-to-function models predict regulatory activity directly from DNA sequence, yet their performance across tasks and biological contexts remains poorly characterized. Here, we benchmarked six models: ChromBPNet, ASAP, Enigma, Borzoi, Enformer and AlphaGenome, across chromatin accessibility, histone modification prediction, transcription factor (TF) motif recognition, regulatory grammar and variant effect prediction, including zero-shot evaluation in acute myeloid leukemia (AML) patient samples. Models showed distinct task-dependent strengths: larger-context models better captured distal accessibility and histone signals, whereas higher-resolution models better resolved key motif bases and TF footprints. Models also differed in capturing composite motif-spacing preferences and predicting variant effects. Notably, models with comparable variant prediction performance in cell lines diverged in AML patient samples, with AlphaGenome excelling in effect detection and Enigma in effect direction and size. Shared prediction failures were associated with low motif density and weak experimental signals. Our benchmark delineates the complementary capabilities and limitations of current models and provides practical guidance for model selection across regulatory genomics applications.

---

## 3. Training text shapes DNA dependence in BioReason-style models

bioRxiv · 预印本 · 2026-12-02 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接研究DNA编码器与LLM结合时训练文本如何影响DNA依赖性，与基因组基础模型和DNA语言模型的表征学习高度相关。
- **任务与验证范围**：输入（DNA序列嵌入+文本提示） → 输出（变异-疾病关联预测）；研究体系：摘要未说明；验证范围：跨KEGG和ClinVar两个基准任务，未涉及跨细胞类型验证
- **核心方法**：评估并训练BioReason风格的多模态模型（DNA编码器+大语言模型），通过受控消融实验分析模型对DNA与文本输入的依赖关系。
- **主要发现与证据**：组合DNA与文本输入未在两个任务上稳定超越单输入基线；模型对DNA的依赖受训练期文本提示可靠性调控，完全可靠的提示移除后性能降至随机水平；模型预测易受无关书面解释干扰。
- **可借鉴点（研究建议）**：在评估预训练基因组学模型时，可借鉴其受控消融思路，验证模型是否真正依赖DNA序列特征而非数据分布捷径（如padding或位置偏置）。
- **迁移边界**：原论文聚焦多模态变异-疾病推理任务，其关于文本捷径的结论不能直接等同于纯序列到功能（如增强子活性）任务；我的padding研究属单模态序列输入的工程偏置问题，跨任务迁移需重新验证。
- **阅读时核实**：原文在将DNA编码器连接到LLM时，DNA序列输入的长度对齐（如padding或截断）是如何处理的？这是否会影响模型对DNA特征的提取与依赖？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.01.770548v1) · [DOI](https://doi.org/10.64898/2026.12.01.770548)

作者：Ramamurthy, A., Shen, L.
来源标注的末位/通讯作者：Li Shen
机构：Icahn School of Medicine at Mount Sinai

### 英文摘要

Connecting DNA encoders to large language models offers a route to genome reasoners that interpret sequence in biological context. A central challenge is ensuring that predictions draw on DNA when accompanying text offers an easier route to the answer. We evaluated released BioReason checkpoints and trained BioReason-style models to examine how training text shapes DNA use and whether combining the inputs improves prediction. On the KEGG variant-to-disease benchmark, models relied strongly on gene names and showed limited DNA dependence under the benchmark's substring-match scoring. On ClinVar, models made predictions that substantially depended on DNA for genes absent from training. Yet combining DNA embeddings with text did not consistently outperform single-input baselines across the two tasks, despite an advantage over text-only LLMs on the KEGG held-out-question split. Controlled experiments linked DNA dependence to the reliability of a text hint during training: more reliable hints reduced reliance on DNA. A nearly perfect hint left useful DNA-based predictions after its removal, whereas a perfectly reliable hint left performance at chance. Written explanations provided another source of influence. When we supplied explanations generated for other examples while keeping the original inputs fixed, forced-choice answers strongly followed the inserted explanations, even after explicit label statements were removed. These findings show that combining DNA embeddings with predictive text can reduce reliance on DNA without consistently improving prediction over single-input baselines. For developers of genome reasoners, this makes it essential to test whether models use the supplied DNA, whether combining DNA with text improves predictive performance, and whether explanations are grounded in the supplied evidence.

---

## 4. Probabilistic Output-Space Multimodal Alignment for Biological Foundation Models

arXiv · 预印本 · 2026-11-30 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：POMA框架统一了MLM和回归目标，在调控基因组学等多模态生物基础模型间建立概率对齐，与我对表观遗传基础模型和representation learning的兴趣高度相关。
- **任务与验证范围**：输入：异构生物基础模型的表征/输出 → 输出：原生观测空间上的概率预测分布；研究物种/细胞体系：摘要未说明；验证范围：跨分子、光谱、蛋白质工程、抗体设计、单细胞多组学和调控基因组学等多个领域
- **核心方法**：提出POMA框架，将分类MLM和MSE统一为原生观测空间上的广义掩码似然目标，通过单位不变的似然比连接异构预训练基础模型。
- **主要发现与证据**：POMA通过保留预测分布，支持相关性感知评分、解析条件设定和贝叶斯证据传播，在包括调控基因组学在内的多个生物学领域验证了其多功能性。
- **可借鉴点（研究建议）**：POMA对连续生物测量值的概率化建模思路，可能为增强子活性（连续值）预测提供不确定性量化和跨模型/细胞类型对齐的新视角。
- **迁移边界**：原论文侧重于跨模态基础模型的对齐与概率推理，我的研究关注特定序列（增强子）的活性预测及padding影响，POMA的跨任务泛化能力不能直接等同于在增强子活性预测上的有效性，需验证其在特定序列到功能任务中的适用性。
- **阅读时核实**：POMA在“调控基因组学”任务中的具体输入输出是什么？是否涉及序列到活性的预测，以及其对连续值回归的处理方式是否优于传统MSE？

[原文](https://arxiv.org/abs/2611.40569)

作者：Aurelien Pelissier
机构：当前 API 未提供机构信息

### 英文摘要

Masked language modeling (MLM) has transformed biological sequence modeling by learning conditional token distributions. However, continuous biological measurements are often modeled through pointwise regression or numerical tokenization, limiting structured probabilistic inference. We introduce Probabilistic Output-Space Multimodal Alignment (POMA), a framework that unifies categorical MLM and mean squared error as special cases of a generalized masked likelihood objective over native observation spaces. By retaining predictive distributions, POMA connects heterogeneous pretrained foundation models through unit-invariant, reference-centered likelihood ratios. The statistical structure of these distributions naturally enables correlation-aware scoring, analytical conditioning, and Bayesian evidence propagation across biological candidates, supporting concurrent prediction, experimental acquisition, and property-conditioned generation. Extensive evaluations across molecules, spectroscopy, protein engineering, antibody design, single-cell multi-omics, and regulatory genomics demonstrate the versatility of this framework. POMA thus establishes native predictive distributions as a reusable interface for multimodal probabilistic reasoning and uncertainty-aware biological discovery.

---

## 5. What is a cell state? A Schrödinger-inspired cell state language for foundation models of life

bioRxiv · 预印本 · 2026-12-02 · 相关性 7/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：探讨了细胞基础模型的token化策略和细胞状态语言，与virtual cell和single-cell perturbation兴趣高度相关。
- **任务与验证范围**：输入：单细胞/Perturb-seq 数据 → 输出：细胞状态语言（CSL）表示及扰动效应预测；研究物种/细胞体系：人类 K562 细胞系；验证范围：摘要未说明是否跨物种，仅在 K562 细胞及 674 个必需基因敲除数据集内验证。
- **核心方法**：基于薛定谔物理约束提出细胞状态语言（CSL），将共调控的跨模态调控程序作为 token（词）构建基础模型范式。
- **主要发现与证据**：在 K562 细胞中，64-128 个程序基因的读数可靠性达 0.77-0.87，远高于单基因的 0.07；在 674 个基因敲除中，单个程序解释了 57% 的转录效应，优于最佳主成分的 30%。
- **可借鉴点（研究建议）**：对于基于序列的预训练基因组学模型，该研究提示 token 粒度选择对模型表征能力可能具有决定性影响，推测在增强子序列建模时，探索以功能性调控模块而非单一碱基作为 token 可能更具生物学意义。
- **迁移边界**：原论文处理的是单细胞表达数据的细胞状态表示，而我的研究是 DNA 序列到增强子活性的预测及 padding 效应评估；CSL 的 token 化思路不能直接迁移到纯 DNA 序列输入任务中，且其结论仅在 K562 细胞系中验证，跨细胞类型泛化未在摘要中体现。
- **阅读时核实**：论文提出的“共调控跨模态调控程序”作为 token 的具体计算定义和提取方式是什么？这种 token 化方法是否依赖于特定细胞类型的先验调控网络知识？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.02.770721v1) · [DOI](https://doi.org/10.64898/2026.12.02.770721)

作者：Liu, L., Yan, J.
来源标注的末位/通讯作者：Liang Liu
机构：DeepVita AI

### 英文摘要

Large language models work because text has a natural unit, the token, that is discrete, composable, predictable from context and meaningful. Foundation models of the cell have no agreed equivalent: they tokenize nucleotides, genes, expression bins or whole cells, and recent benchmarks show that many still fail to beat linear baselines on perturbation prediction. We argue that Erwin Schrodinger's What Is Life? already contains the physical constraints that a cellular token must satisfy. His {surd}n argument fixes the minimum size of a reliable biological word; his aperiodic crystal implies a finite lexicon used in non-repeating combinations; his "order from order" and negentropy make a cell state a maintained probability distribution rather than a point; and his 1931 bridge problem prescribes how to infer dynamics from destructive snapshots. From these principles we propose a cell state language (CSL) in which co-regulated, cross-modal regulatory programs are the words, cells are sparse sentences, tissues are discourse and perturbations are verbs, and we state eight falsifiable predictions that distinguish CSL from gene-level tokenization. We tested three in public Perturb-seq data: two are supported and one is partly supported. In unperturbed K562 cells a single gene is a nearly unreadable unit (median reliability 0.07), while readouts of 64-128 program genes reach 0.77-0.87, and their noise falls with gene number at the {surd}n rate but only weakly with sequencing depth. Across 674 essential-gene knockouts, one program explains a median 57% of a held-out knockout's transcriptional effect, against 30% for the best principal component learned from the same data and about 180 single genes for half of the effect, and subunits of the same complex consistently select the same program. Combined perturbations are more nearly additive in program space than with random gene sets, though not significantly more than with single genes.

---

## 6. Retrieval, not pretraining: Zo-1 sets the state of the art in single-cell perturbation prediction

arXiv · 预印本 · 2026-12-02 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：单细胞扰动预测的SOTA方法，直接命中research_interests中的single-cell perturbation和virtual cell方向。
- **任务与验证范围**：输入：单细胞扰动查询条件（基因/化学） → 输出：单细胞扰动响应（基因表达计数）；物种/细胞体系：摘要未说明；验证范围：涵盖未见扰动、跨上下文迁移、零样本细胞系及药物剂量条件，具备跨细胞类型验证。
- **核心方法**：基于核加权的检索与降秩重缩放算子，结合重新中心化流和可靠性头，无需预训练直接预测单细胞扰动响应。
- **主要发现与证据**：无需预训练的0.52M参数模型在未见扰动、跨上下文迁移和零样本细胞系等任务上全面超越已发布的预训练基础模型（如零样本细胞系Pearson Δ 0.756 vs 0.597）。
- **可借鉴点（研究建议）**：对于增强子活性预测，可探索基于已知表观遗传特征的检索与重缩放方法，作为预训练序列模型的替代或基线，特别是在跨细胞类型泛化时。
- **迁移边界**：原论文任务是单细胞扰动响应预测（基于已有扰动数据检索），而我的任务是DNA序列到增强子活性的预测。原论文的检索方法依赖于存在相关的已测量扰动响应，这与从序列直接预测增强子活性的范式不同，不能直接假设检索能替代序列编码。
- **阅读时核实**：检索方法中的核函数是如何定义“相关扰动”的？在缺乏足够相似扰动数据的冷启动场景下，该方法的性能如何下降？

[原文](https://arxiv.org/abs/2612.04139)

摘要提供的链接（未核验可用性）：[资源 1](https://github.com/Zo-Labs/zo-1)

作者：Danai Brilli, Maria Georgila
机构：当前 API 未提供机构信息

### 英文摘要

We present a single-cell perturbation-response model that is state of the art on every task we can test: unseen perturbations, cross-context transfer and zero-shot cell lines, genetic and chemical, against every method with released code or weights. It uses no pretraining corpus: its accuracy comes from a 0.52M-parameter operator fitted in closed form in six seconds on a CPU. On unseen single-gene perturbations it leads 14 of 16 benchmark columns, by two- to fivefold on the metric that removes the predict-the-mean degeneracy. On cross-context genetic transfer it wins 86 of 92 paired comparisons against a released foundation model; on held-out Tahoe-100M drug-dose conditions, 32 of 42 against that model's few-shot arm; and on zero-shot cell lines, it beats its zero-shot arm on all five held-out lines (0.756 vs. 0.597 Pearson $Δ$). The method is retrieval and rescaling: a kernel weights measured responses to related perturbations, and a reduced-rank operator carries them into the query context. A recentred flow adds cell-level shape without moving the mean, and a decoder produces counts, changing only the kernel switches tasks. A reliability head lets the model decline queries: answering only the half it ranks most reliable raises mean Pearson $Δ$ from 0.503 to 0.732. We release the model publicly for anyone to use, with code at https://github.com/Zo-Labs/zo-1.

---

## 7. HydraFlow: A Controlled Comparison of Guidance Mechanisms for 5'UTR Design

arXiv · 预印本 · 2026-12-02 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：利用预训练RNA编码器和生成模型进行5'UTR序列设计，与序列到功能预测及增强子设计思路高度契合。
- **任务与验证范围**：输入：5'UTR设计目标（如MRL、MFE） → 输出：生成的5'UTR序列；研究物种/细胞体系：摘要未说明；验证范围：2D基准测试及MPRA文库（针对不同引导机制，未涉及跨细胞类型验证）
- **核心方法**：基于RNA预训练编码器构建离散流生成平台，对比无分类器引导与预测器引导等六种生成机制。
- **主要发现与证据**：在MPRA实验中，预测器引导方法在MRL、MFE和GC含量上的平均归一化Wasserstein-1距离为27%-30%，优于无分类器引导方法的约43%；DGM-post比Logit-CFG学到的校正更接近oracle。
- **可借鉴点（研究建议）**：利用预训练编码器构建生成模型并使用精确后验诊断来评估生成序列与自然序列分布匹配度的范式，可推测用于评估预训练DNA模型在序列功能任务中的表征保真度。
- **迁移边界**：原论文为5'UTR序列生成任务及RNA预训练模型，我的研究为DNA增强子活性预测及padding影响评估。生成模型的引导机制无法直接迁移至判别性预测任务，且跨分子（RNA/DNA）和跨任务（生成/预测）的泛化未经验证。
- **阅读时核实**：预训练RNA编码器在处理不同长度序列输入时采用了何种padding策略，该策略是否对生成分布的评估指标（如Wasserstein距离）产生潜在影响？

[原文](https://arxiv.org/abs/2612.03343)

作者：Jae-Won Lee, Sang-Heon Lee, Seungjin Choi, Hyunjin Shin
机构：当前 API 未提供机构信息

### 英文摘要

Designing 5'UTRs with desired translational properties requires searching a sequence space far larger than any assay can cover. Guided discrete generative models can steer samples toward a target property, but attaining the target does not establish that the samples resemble the sequences that naturally satisfy it. We present HydraFlow, a shared discrete-flow platform built on the RNA-pretrained HydraRNA encoder, and use it to conduct a controlled comparison of three classifier-free and three predictor-guided mechanisms for mRNA 5'UTR design. We test these methods on a 2D benchmark with a closed-form conditional and an MPRA library targeting mean ribosome load (MRL) and minimum free energy (MFE). An exact-posterior diagnostic shows that logit-level classifier-free guidance (Logit-CFG) and posterior-based discrete guidance matching (DGM-post) share the same ideal posterior at $γ$=1, yet DGM-post learns a correction closer to the oracle. In MPRA, predictor-guided methods achieve mean normalized Wasserstein-1 distances of 27% to 30% across MRL, MFE, and GC content, versus approximately 43% for classifier-free methods. These results highlight differences in distributional fidelity and computational efficiency among guidance methods for 5'UTR generation.

---

## 8. CreatiPhage-Prot: Towards modular phage genome design with a fill-in-the-middle protein language model

bioRxiv · 预印本 · 2026-12-01 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：使用蛋白质语言模型进行噬菌体基因组设计，其序列生成与设计思路对增强子设计有间接启发。
- **任务与验证范围**：输入：噬菌体基因组序列及目标蛋白家族/类别 → 输出：填补或重写的特定基因座蛋白质序列；研究体系：噬菌体；验证范围：8个PHROG家族的16个保留位点，摘要未说明跨细胞类型验证。
- **核心方法**：采用 Fill-in-the-middle 范式的条件蛋白质语言模型（107.4M参数），结合聚类平衡适应策略进行序列生成。
- **主要发现与证据**：提供目标家族和类别信息后，模型将目标家族 top hits 从 2 提升至 313/400；生成的序列在 AlphaFold 3 预测中与天然参考结构高度匹配（如 7BOY C6 环的 TM 分数为 0.973-0.986），并在分子动力学模拟中保持稳定。
- **可借鉴点（研究建议）**：Fill-in-the-middle 范式在固定相邻序列重写中间序列时的思路，或许可用于推测或建议评估预训练基因组学模型中 padding 或缺失区域对增强子上下文特征提取的影响。
- **迁移边界**：原论文针对噬菌体蛋白质序列的生成与结构验证，而我的研究关注 DNA 序列的增强子活性预测及表观遗传特征；蛋白质序列的生成策略不能直接等同于 DNA 序列的回归/分类预测，且跨序列类型（蛋白 vs DNA）的泛化能力未经验证。
- **阅读时核实**：模型在 fill-in-the-middle 过程中如何处理上下文序列的长度限制或 padding 策略，以保证相邻序列固定时的生成质量？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.29.769981v1) · [DOI](https://doi.org/10.64898/2026.11.29.769981)

作者：ding, h., Wu, N., Qiu, T.
来源标注的末位/通讯作者：Tianyi Qiu
机构：Fudan University

### 英文摘要

Many phage design questions start from a genome of interest and one protein to change. We developed CreatiPhage Prot, abbreviated CP Prot, a 107.4 million parameter protein language model that fills gaps in ordered phage coding sequence records, so one locus can be rewritten while neighbors stay fixed. Across 16 held out loci from eight PHROG families, supplying the target family and category raised requested family top hits from 2 to 313 of 400 draws and confident ESMFold predictions up to 1,000 residues with pLDDT of at least 70 from 40 to 320. Generated sequences shared a median 40.7% global identity with their closest detected training hit, with one exact copy in 400 draws. At a chosen locus, family adapted CP Prot generated diverged proteins up to approximately 800 residues whose predicted structures aligned nearly end to end with natural references. Rewriting the tail nozzle locus of phage PS3 1 with cluster balanced adaptation lowered median identity to the closest adaptation set homolog from 88.1% to 53.0% across 72 draws, and monomers of 33.5 to 63.9% identity superimposed onto the 790 residue T7 cryo EM subunit 7BOY with minimum TM scores of 0.882 to 0.923. Folded as six chain complexes with template free AlphaFold 3, seven designs of 51.1 to 63.9% identity matched the 4,740 residue 7BOY C6 ring at TM scores of 0.973 to 0.986 and recovered 56.3 to 73.0% of inter chain contacts. For the cyanophage bilin lyase CpeT, adaptation raised matches to the 1.8 Angstrom crystal structure 5HI8 from 0 to 71 of 72 draws at median identity of 49.7%. Rebuilt 3Z phycoerythrobilin holoproteins aligned with 5HI8 across 130 to 133 residues, and 11 of 37 confident designs, down to 44.1% identity, stayed within natural P HM1 chromophore stability bounds across 50 ns explicit solvent trajectories.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-11-30 00:00, 2026-12-03 00:00) UTC；抓取 arxiv 55/biorxiv 213/pubmed 362 → 粗筛 77 篇 → LLM 选中 8 篇
