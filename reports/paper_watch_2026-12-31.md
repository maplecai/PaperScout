# Paper Scout 日报 2026-12-31

共推荐 **10** 篇论文。

## 1. Functional Characterization of the Human and Mouse Genome

bioRxiv · 预印本 · 2026-12-29 · 相关性 9/10

**研究关联：当前课题直接相关**

- **为什么值得看**：ENCODE 的跨细胞背景功能测定资源及 K562 多模态对照，直接关系到你的项目如何区分报告基因活性与内源调控效应，并判断表观特征应解释哪类信号。
- **任务与验证范围**：输入：人和小鼠的候选顺式调控 DNA 片段或内源基因组位点 → 输出：报告基因活性、CRISPR 扰动效应及整合后的功能调控元件目录。实验覆盖多种细胞系和细胞状态，七种测定方式的直接比较在 K562 细胞中进行；是否在其他细胞类型中重复该比较，摘要未说明。
- **核心方法**：通过大规模报告基因实验与 CRISPR 功能扰动筛选，比较不同测定方式捕捉的调控活性，并整合得到共识元件集。
- **主要发现与证据**：研究汇总了 166 项报告基因实验和 135 项 CRISPR 功能实验，鉴定出 406,818 个功能活性元件，这些元件在 DNase 超敏位点显著富集；整合后得到 33,953 个共识调控元件。K562 中七种测定方式的比较表明，报告基因实验主要反映 DNA 序列特征，而 CRISPR 筛选结果更依赖细胞类型特异的染色质状态。
- **可借鉴点（研究建议）**：建议按实验类型分别构建预测标签，并在留出细胞类型上检验虚拟表观遗传特征能否为游离型报告活性预测提供超出 DNA 序列的增量信息；这不是论文已验证的结论。
- **迁移边界**：原论文比较的是实验读出，不是序列到活性的预测模型；游离型报告活性与内源 CRISPR 扰动效应不宜作为等价标签，多细胞体系的实验覆盖也不等于预测模型能跨细胞类型泛化。摘要未说明报告实验中哪些采用游离型设计，也未评估虚拟表观遗传特征或预训练模型的序列填充（padding）效应。
- **阅读时核实**：K562 中用于区分序列与染色质贡献的比较，是否在相同候选元件上配对了游离型报告读出与内源 CRISPR 扰动读出？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.23.776256v1) · [DOI](https://doi.org/10.64898/2026.12.23.776256)

作者：Ko, K.-Y., Shigaki, D., Skubi, B. et al. (14 authors)
来源标注的末位/通讯作者：Keith Siklenka
机构：Altius Institute for Biomedical Sciences, Seattle, WA

### 英文摘要

Gene regulatory elements control patterns of gene expression across the human body. Chromatin accessibility and transcription factor occupancy mark millions of putative regulatory elements; however, determining which elements are functional requires direct testing via reporter assays and perturbation screens. Here, as part of the ENCODE Functional Characterization Center, we present 166 reporter and 135 CRISPR based functional assays across diverse cell lines and states to catalogue cis-regulatory activity in the human and mouse genomes. In total, we identify 406,818 functionally active elements strongly enriched at DNase hypersensitive sites. Comparing seven modalities of functional characterization assay in K562 cells, we show reporter assays primarily reflect DNA sequence, whereas CRISPR screens depend on cell-type-specific chromatin state. Distinct assay designs detect separate regulatory subclasses, and through integrating them we establish a consensus set of 33,953 regulatory elements. Finally, we show that functionally active elements can physically interact with promoters in the absence of local CTCF and cohesin binding. Together, these results define the distinct sequence and chromatin features captured by each assay, relate enhancer subclasses and 3D architecture to regulatory activity, and establish a reference benchmark to design and interpet future functional genomic studies.

---

## 2. OneGenome-Rice: A genomic foundation model for rice.

Molecular plant · 期刊文献 · 2026-12-29 · 相关性 8/10

**研究关联：当前课题直接相关**

- **为什么值得看**：该水稻 DNA 基础模型直接评估了序列到染色质可及性、组蛋白修饰和增强子强度的预测，但摘要未涉及填充策略或跨细胞类型的游离型增强子活性预测。
- **任务与验证范围**：输入 → 输出：基因组 DNA 序列 → 增强子强度、染色质可及性、组蛋白修饰等预测；基因表达预测使用 DNA 序列，也可结合染色质可及性谱。研究体系：栽培稻及其野生近缘种，具体组织或细胞类型摘要未说明。验证范围：23 项水稻专用任务，并评估了向其他植物物种的泛化；是否跨细胞类型验证、增强子测定是否采用游离型报告体系，摘要未说明。
- **核心方法**：在 422 个栽培稻和野生稻基因组上预训练含 12.5 亿参数的混合专家 Transformer，以单核苷酸分辨率支持最长 1 Mb 的输入序列。
- **主要发现与证据**：在包含另外 6 个基因组基础模型的 23 项水稻任务基准中，OGR 的参数量比 Evo2-7B 少 82%，总体排名相近，8 项排名第一、12 项进入前二。其在增强子强度、染色质可及性和组蛋白修饰预测中表现较好，但在剪接位点识别和编码序列鉴定中相对较弱，对其他植物物种的泛化也有限。
- **可借鉴点（研究建议）**：可借鉴其序列与可及性联合预测表达的思路，在自己的游离型增强子数据中对照序列基线，检验加入虚拟表观遗传特征后是否能改善留出细胞类型上的预测。
- **迁移边界**：水稻序列到调控功能的建模可作为方法参考，但增强子强度基准不能直接等同于游离型增强子活性预测；表达任务中结合可及性谱也不等于验证了虚拟表观遗传特征对增强子预测的价值。摘要未报告跨细胞类型验证或填充策略的对照实验，不能从长上下文能力推断填充对预测的影响。
- **阅读时核实**：增强子强度基准的训练集与测试集是按序列随机划分，还是按组织或细胞类型整体留出？

[原文](https://pubmed.ncbi.nlm.nih.gov/43254957/) · [DOI](https://doi.org/10.1016/j.molp.2026.12.017)

作者：Bilian Qian, Chengwei Liang, Chao Qin et al. (47 authors)
来源标注的末位/通讯作者：Ziqing Deng
机构：OneGenome-Rice Team, Hangzhou 311100, China; State Key Laboratory of Genome and Multi-omics Technologies, BGI Research, Shenzhen 518083, China

### 英文摘要

Genomic foundation models offer new opportunities to interpret genomic sequences and biological functions. However, despite substantial advances in developing general-purpose and human-centric genomic foundation models, crop-specific models that capture extensive genomic diversity of cultivated rice and its wild relatives remain largely unexplored. Here we introduce OneGenome-Rice (OGR), a rice genomic foundation model pre-trained on 422 high-quality genomes of cultivated and wild rice. OGR is built upon a Mixture of Experts (MoE) transformer architecture with 1.25 billion parameters and supports an ultra-long context window of up to 1 Mb at single-nucleotide resolution. We established a comprehensive benchmark comprising 23 rice-specific tasks and evaluated OGR along with six other genomic foundation models. Compared with Evo2-7B, OGR has 82% fewer parameters but achieves comparable overall rankings across the 23 rice-specific benchmark tasks, ranking first in eight tasks and among the top two in 12 tasks. OGR performs particularly well in variety classification and the prediction of chromatin accessibility, histone modifications, enhancer strength and genotypes, whereas its performance is relatively weaker in splice site recognition and coding sequence identification, and its generalization to other plant species remained limited. Furthermore, we developed four OGR-based frameworks (OGR-Introgression, OGR-Prediction, OGR-Regulation and OGR-Mapping) and demonstrated the broad utility of OGR in identifying indica-japonica subspecies introgression, predicting gene expression from DNA sequences alone or in combination with chromatin accessibility profiles, and attention-based mapping of trait-associated genetic loci. Taken together, these results establish OGR as a promising computational foundation for rice functional genomics and precision breeding. The model weights, source code, and benchmark suite of OGR have been released for academic research and a web-based platform has been established for public access to OGR.

---

## 3. Zero-shot perturbation forecasting with a biophysical virtual regulatory network

bioRxiv · 预印本 · 2026-12-30 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：该研究直接契合虚拟细胞与扰动响应预测兴趣，重点是无需配对表观组数据即可预测未见调控因子扰动后的转录响应，而非增强子活性预测。
- **任务与验证范围**：参考 DNA 与未见调控因子的遗传扰动 → 转录响应预测；物种为人类，具体细胞体系摘要未说明。摘要报告了无需重新训练即可在多种人类细胞谱系中进行预测，但是否采用整类细胞留出验证，摘要未说明。
- **核心方法**：PerturboCast 通过本体条件化的突变建模、染色质门控和蛋白互作路径构建可解释的虚拟基因调控网络，并将其嵌入基于三维蛋白折叠的扰动预测，不依赖配对表观组数据。
- **主要发现与证据**：在物理结合评估中，PerturboCast 排名第一，而基于表达推断的调控网络与单细胞基础模型接近随机水平。摘要报告未见调控因子的响应预测相关性提高了 42%，但未说明该提升的比较基线及相关系数绝对值。
- **可借鉴点（研究建议）**：可借鉴其显式引入染色质门控的思路，在我的增强子活性预测中通过消融检验虚拟表观遗传特征是否提供超出 DNA 序列的预测信息；这是待验证的建议。
- **迁移边界**：原任务预测遗传扰动后的转录响应，并非由 DNA 序列预测游离型增强子活性；原生染色质门控在游离型报告体系中未必适用。多谱系结果不等于增强子预测的跨细胞类型泛化证据，论文也未评估预训练基因组模型的 padding 影响。
- **阅读时核实**：多谱系零样本评估是否将测试细胞类型整体排除在建模与校准之外，还是仅在已覆盖的细胞谱系中留出调控因子？

[原文](https://www.biorxiv.org/content/10.64898/2026.06.05.729520v1) · [DOI](https://doi.org/10.64898/2026.06.05.729520)

作者：Yang, Z., Huang, S., Bai, G., Guo, Y., Quan, C., Wang, J., Dong, J., Li, S. Z.
来源标注的末位/通讯作者：Stan Z. Li
机构：Westlake University

### 英文摘要

Forecasting transcriptional responses to untested genetic perturbations is central to virtual cells. Yet data-inferred gene regulatory networks (GRNs) depend on co-expression or matched multi-omics, whereas GRN-free deep models compress intracellular cascades into opaque black-box endpoints that extrapolate poorly. Here we introduce PerturboCast, embedding an interpretable virtual GRN directly into three-dimensional protein-fold perturbation forecasting without paired epigenomics. Assembled from reference DNA via ontology-conditioned mutagenesis, chromatin gating and protein-interaction routing, it scales white-box regulation beyond motif-bearing transcription factors to thousands of indirect regulators. Expression-inferred GRNs and single-cell foundation models score near chance on physical binding, whereas PerturboCast ranks first, reflects pan-cancer codependencies and lifts unseen-regulator response correlation by 42%. Without retraining, it resolves divergent stress pathways, generalizes across genome-wide non-essential regulators and diverse human lineages, and powers PerturboCast-Agent for model-agnostic prioritization, calibration and cross-readout verification. Overall, PerturboCast establishes interpretable, scalable white-box scaffolds for virtual-cell discovery.

---

## 4. Codar-DNA-Bench: systematic evaluation of DNA language models on homologous and repetitive regions of the human genome

arXiv · 预印本 · 2026-12-28 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接评估预训练 DNA 语言模型对同源拷贝、重复区域和少数关键碱基差异的识别能力，但未比较 padding 策略或测试调控活性预测。
- **任务与验证范围**：输入：人类基因组 DNA 序列窗口及受控构造的序列样本 → 输出：旁系同源拷贝判别、拷贝定位与差异碱基识别，以及重排、单倍型重组和串联重复相关的任务答案。验证覆盖 555 个受控测试项，包含模拟后代；具体细胞体系及是否跨细胞类型验证，摘要未说明。
- **核心方法**：构建覆盖五类同源与重复区域任务的受控基准，用固定解码器评估六个 DNA 语言模型，以任务专用算法为基线，并考察解码器校准和 LoRA 微调。
- **主要发现与证据**：六个 DNA 语言模型的总分为 9.41–42.42（满分 100），任务专用算法得 82.52；GENE​Rator-3B 区分旁系同源序列与对照的 AUROC 为 0.853，但两个 Evo 2 模型识别拷贝间差异碱基的平均召回率仅为 0.129 和 0.102，且在 100 个窗口中，没有任何受测 DNA 语言模型完整、精确地找出任一窗口的全部拷贝边界，而序列比对在 81 个窗口中做到。固定侧翼使仅凭长度的规则也能定位重复区域；100 个模拟后代中有 38 个在加噪前可由多种重组历史产生同一序列。
- **可借鉴点（研究建议）**：建议借鉴其捷径对照：对同一增强子序列仅改变填充长度或位置、保持有效碱基和虚拟表观遗传特征不变，检验预测是否对填充布局敏感；这不是论文已验证的结论。
- **迁移边界**：原论文评估人类 DNA 序列的同源识别与局部定位，不预测增强子活性，也未报告虚拟表观遗传特征、填充效应或跨细胞类型泛化的验证；可迁移的是受控评测设计，而非性能结论。
- **阅读时核实**：原文是否在保持串联重复本体不变的配对样本中独立改变侧翼长度，并分别报告模型和仅凭长度的基线的定位表现？

[原文](https://arxiv.org/abs/2612.44391)

作者：Zhuoxiao Yang, Yifan Fu, Yuen Zeng et al. (11 authors)
机构：当前 API 未提供机构信息

### 英文摘要

Background: Assigning a variant to a gene copy may depend on a few distinguishing bases. Benchmarks of gene function and regulatory activity rarely test whether DNA language models can locate each copy and identify those differences. Results: We developed Codar-DNA-Bench with 555 controlled items spanning paralog discrimination, copy localization, rearrangements, haplotype recombination and tandem repeats in human DNA. Six DNA language models with fixed decoders scored 9.41-42.42 out of 100 overall, compared with 82.52 for task-specific algorithms. The best-performing pretrained DNA model, GENERator-3B, distinguished paralogous sequences from controls (AUROC 0.853), whereas the Evo 2 models detected few of the nucleotide differences between copies (mean recall 0.129 and 0.102). None of the models recovered all copy boundaries exactly in any of 100 windows. Alignment did so in 81. After decoder calibration, Evo 2 40B scored 4.18 points below Evo 2 7B (95% confidence interval for 40B minus 7B [-6.49, -1.82]). PEFT LoRA increased Original All-5 from 41.49 to 46.88 for Evo 2 7B. In exploratory comparisons under mixed output budgets, some general-purpose models scored highly on individual tasks. Fixed flanks allowed a length-only rule to locate repeats. For 38 of 100 simulated offspring, multiple histories yielded the same sequence before noise was added. Conclusions: Recognizing related sequences did not ensure accurate localization or variant calling. Codar-DNA-Bench measures these capabilities separately and identifies cases in which the sequence cannot uniquely determine the answer.

---

## 5. Automating model development for scientific investigation

bioRxiv · 预印本 · 2026-12-30 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：该研究将自动化建模用于 DNA 序列到调控活性的预测，并比较染色质信号的组合规则，但未直接检验跨细胞类型的游离型增强子活性预测或填充策略。
- **任务与验证范围**：DNA 序列 → 调控活性；染色质测量 → 增强子–靶基因连边预测；转录因子结合建模的具体输入和输出形式摘要未说明。研究物种、细胞体系及是否跨细胞类型验证，摘要未说明。
- **核心方法**：EvoLoop 由研究者设定搜索目标与约束，引导 AI 编程代理并行提出、实现并迭代候选模型，以比较预测表现或检验建模假设。
- **主要发现与证据**：在调控基因组学的 14 轮建模探索中，DNA 序列到调控活性的任务很快找到优于既有预测器的模型，且多种架构表现相近；摘要未给出基线名称或提升幅度。转录因子结合任务中，不同机制可同样解释已有观测，但其预测差异可用于提出区分机制的实验；摘要未报告这些实验是否实施。
- **可借鉴点（研究建议）**：可借鉴其受约束的模型搜索：建议固定数据划分与训练预算，分别比较虚拟表观遗传特征的融合方式和预训练模型的 padding 策略，以区分两者的影响。
- **迁移边界**：序列到调控活性的任务与增强子活性预测相关，但摘要未说明其活性读出是否来自游离型报告体系；用于增强子–靶基因连边的染色质测量也不等同于用于活性预测的虚拟表观遗传特征。论文未在摘要中报告 padding 对照或跨细胞类型泛化证据。
- **阅读时核实**：序列到调控活性的任务是否使用了独立于代理迭代选模过程的最终测试集来比较候选模型与既有预测器？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.23.776578v1) · [DOI](https://doi.org/10.64898/2026.12.23.776578)

作者：Koo, P., Koo Lab,
来源标注的末位/通讯作者：Peter Koo
机构：Cold Spring Harbor Laboratory

### 英文摘要

Developing computational models has traditionally required specialized expertise and extensive iteration. With the rise of AI coding agents, we asked how researchers might approach a scientific problem if they could delegate much of this work and explore many alternative models in parallel. We developed EvoLoop, a framework that allows researchers to direct these agents as they propose, implement and refine computational models. We applied EvoLoop in 14 modeling campaigns in regulatory genomics. In predicting regulatory activity from DNA sequence, we were struck by how quickly we could outperform established predictors and how many different architectures performed comparably well. We directed subsequent searches toward developing faster, more accurate predictors and improving predictions for sequences underrepresented in the training data. By restricting searches to simple rules for combining chromatin measurements, we could examine which biological assumptions improved our ability to link enhancers to their target genes. In modeling transcription factor binding, we deliberately sought different mechanisms that could account for the same experimental observations comparably well. Differences in the predictions of competing mechanisms suggested experiments that could distinguish among them. As the development of competitive models becomes increasingly routine, greater weight should be given to what we learn from comparing them, the new capabilities they afford and the scientific questions they enable us to address.

---

## 6. CellCodex: An LLM-Based Virtual Cell for Genetic and Pharmacological Perturbations

arXiv · 预印本 · 2026-12-30 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接契合虚拟细胞与扰动响应预测方向，尤其是对缺少实测基线表达谱的未见细胞系进行预测，但任务并非跨细胞类型增强子活性建模。
- **任务与验证范围**：遗传敲低或小分子扰动及查询细胞系信息 → 按预测差异表达方向排序的上调和下调基因列表。涉及 CRISPRi 敲低筛选和 Tahoe-100M 药物筛选，药物评估涉及 8 个训练癌细胞系；物种摘要未说明。验证覆盖 960 个留出扰动，并展示了为无表达谱的谱系选择参照细胞系的能力；独立留出细胞系的评估规模及分项性能摘要未说明。
- **核心方法**：采用无需任务特异训练的检索增强推理：将训练筛选整理为定量数据库，并通过迭代复盘预测误差和综合训练语料构建分层参考手册，再由冻结的大语言模型最多进行三轮工具调用，生成基因排序。
- **主要发现与证据**：在 560 个留出 CRISPRi 敲低和 400 个留出药物处理上，差异表达方向 F1 相较直接提示分别提高至 2.45 倍（16.53 对 6.76）和 17.6 倍（27.53 对 1.57）。遗传任务的 12 项指标均在与 9 个任务专用基线的比较中排名第一；留出化合物的细胞系内区分得分最高（0.610），且在 8 个训练癌细胞系中的 7 个上，药物方向 F1 优于所有神经网络和生物嵌入基线。
- **可借鉴点（研究建议）**：可借鉴其参照细胞系检索思路，在严格留出目标细胞类型的条件下，检验相似细胞类型的参考信息能否改善基于虚拟表观遗传特征的增强子活性预测；这不是论文已验证的结论。
- **迁移边界**：原任务预测扰动后的转录响应方向，不是从 DNA 序列预测游离型增强子活性，也未评估预训练基因组模型的 padding 效应；留出扰动和训练细胞系内的结果不能视为跨细胞类型泛化证据。
- **阅读时核实**：无表达谱谱系是否接受了独立留出评估，即目标细胞系的筛选数据既未进入定量数据库，也未用于构建参考手册，并单独报告了方向 F1？

[原文](https://arxiv.org/abs/2612.48313)

作者：Mutian Hong
机构：当前 API 未提供机构信息

### 英文摘要

Predicting how genetic knockdowns and small-molecule drugs remodel cellular transcription is a central challenge for virtual cell modeling. Existing expression-space models rely on measured baseline profiles ($μ_0$) for each query cell line, limiting use on unprofiled lineages and often blurring gene-level specificity on unseen targets. Frontier large language models (LLMs) carry extensive biological knowledge for perturbation reasoning, yet direct prompting still yields low whole-transcriptome differential expression accuracy. Here we present CellCodex, a training-free virtual cell built on a frozen LLM that predicts directional differential expression for genetic and chemical perturbations without task-specific training or baseline profiles for unseen cell lines. Offline, CellCodex organizes training screens into a quantitative experimental database and compiles a hierarchical reference handbook via iterative prediction-error reflection followed by full-corpus synthesis across pathways, assay platforms, and training cell lines. At inference time, frozen GPT-6.3-Astra queries both resources over up to three rounds of tool use and outputs ranked upregulated and downregulated gene lists. Across 960 held-out perturbations spanning 560 CRISPRi knockdowns and 400 Tahoe-100M drug treatments, CellCodex raises directional F1 2.45-fold over direct prompting on genetics (16.53 vs. 6.76) and 17.6-fold on drugs (27.53 vs. 1.57). It ranks first on all twelve genetic metrics against nine task-specific baselines, achieves the highest within-cell-line discrimination on held-out compounds (0.610) while outperforming all neural and bio-embedding baselines in directional F1 on seven of eight training cancer lines, and autonomously selects biologically homologous training cell lines for unprofiled lineages.

---

## 7. Why Summary-Statistic-Based Models Lead in Perturbation Prediction: Data Heterogeneity and Cross-Context Similarity

bioRxiv · 预印本 · 2026-12-29 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接切中虚拟细胞的跨背景扰动预测，也为你的增强子项目评估跨细胞类型泛化提供了可迁移的诊断思路。
- **任务与验证范围**：输入：其他细胞背景中实测扰动响应的汇总统计量（伪批量表达变化和差异表达统计量）→ 输出：目标细胞系的转录表达扰动响应。研究体系为多个细胞系，物种及具体细胞系名称摘要未说明。验证包括跨测序平台训练与评估、留出细胞系，以及细胞系和扰动均未见的设定。
- **核心方法**：通过跨平台数据比较和留出细胞系的响应分解评估现有模型，并用仅含 8 个可学习参数的相似性迁移模型检验跨背景响应相似性对基准表现的解释力。
- **主要发现与证据**：同一细胞系中，跨平台测得的差异表达基因重叠很低（平均 Jaccard 指数 < 0.1），在训练或评估中引入跨平台数据均降低预测表现。现有模型对跨细胞系共享响应的预测相关系数最高达 0.95，但对细胞系特异残差的偏相关系数 ≤ 0.18；在细胞系和扰动均未见时，8 参数相似性迁移模型在 13 项指标上与最先进模型表现相当。
- **可借鉴点（研究建议）**：建议在跨细胞类型增强子活性评估中加入共享活性基线，并单独检验虚拟表观遗传特征是否改善对细胞类型特异残差的预测。
- **迁移边界**：原论文依赖其他细胞背景中的实测扰动统计量来预测转录响应，并非从 DNA 序列预测游离型增强子活性；其跨细胞系结果不能证明增强子模型可跨细胞类型泛化，论文也未评估序列填充（padding）的影响。
- **阅读时核实**：在细胞系和扰动均未见的设定中，8 参数迁移模型在推理时可使用哪些实测响应统计量？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.25.776748v1) · [DOI](https://doi.org/10.64898/2026.12.25.776748)

作者：Guo, S., Qi, X., Wang, H., Tong, W., Jin, H., Li, Q., li, x.
来源标注的末位/通讯作者：xin li
机构：Institute of Zoology, Chinese Academy of Sciences

### 英文摘要

Predicting cellular responses to perturbations across diverse cellular contexts is a central goal of AI virtual cell modelling. Scaling training data and model capacity is expected to help these models capture underlying regulatory mechanisms. However, the models that currently lead perturbation-prediction benchmarks and the Virtual Cell Challenge follow a different strategy, taking summary statistics of measured responses in other cellular contexts, namely pseudobulk expression changes and differential-expression statistics, directly as inputs. To examine the basis of this advantage, we analysed the heterogeneity and the similarity of the data, and what these models learn from them. Perturbations measured on different sequencing platforms shared few differentially expressed genes within the same cell line (mean Jaccard index < 0.1), and cross-platform data reduced predictive performance when introduced at either evaluation or training. Decomposing responses in held-out cell lines showed that existing models recover the component shared across cell lines well (r up to 0.95) but predict the cell-line-specific residual poorly (partial correlation [&le;] 0.18). When both cell lines and perturbations were unseen, a similarity-based transfer method with eight learnable parameters matched state-of-the-art models across 13 evaluation metrics. Together, these findings suggest that similarities in perturbation responses across cellular contexts can largely account for high benchmark performance on current leading models, whereas data heterogeneity and batch effect may constrain the learning of context-specific effects. Advancing virtual cell models beyond this limitation require more consistent perturbation measurements and the integration of multimodal biological information.

---

## 8. Predictable perturbations have good neighbors

bioRxiv · 预印本 · 2026-12-29 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：针对单细胞扰动预测，检验先验表征的邻域结构是否支撑未见扰动的泛化，并提供可直接比较的简单基线。
- **任务与验证范围**：输入：待预测的基因扰动、先验知识嵌入及训练集中的 Perturb-seq 响应 → 输出：未见扰动的下游转录组响应。验证覆盖 13 个数据集；研究物种、细胞体系及是否采用跨细胞类型划分，摘要未说明。
- **核心方法**：逐扰动比较其在先验知识嵌入与实测响应空间中的近邻一致性，并以单参数 Nadaraya–Watson 核回归按嵌入相似度加权训练扰动的响应。
- **主要发现与证据**：在 13 个数据集和所有受测模型中，预测表现均与近邻一致性强相关；一致性最高的扰动对数据集整体表现贡献不成比例，且富集于已知生物过程。核回归在全部 13 个数据集上的表现达到或超过另外 5 种模型架构。
- **可借鉴点（研究建议）**：可在固定细胞类型内检验虚拟表观遗传特征的近邻与实测游离型增强子活性的近邻是否一致，并据此分层报告预测误差；这是对本课题的建议，不是论文已验证的结论。
- **迁移边界**：原论文从基因扰动及其先验嵌入预测转录组响应，并非从 DNA 序列预测增强子活性；可借鉴近邻诊断和核回归基线，但结果不能作为跨细胞类型泛化或预训练模型 padding 效应的证据。
- **阅读时核实**：对每个留出的测试扰动，计算近邻一致性时，实测响应空间中的候选近邻是仅来自训练集，还是也包含其他测试扰动？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.19.775237v1) · [DOI](https://doi.org/10.64898/2026.12.19.775237)

作者：Presman, S., Jones, B. C., Platig, J.
来源标注的末位/通讯作者：John Platig
机构：University of Virginia

### 英文摘要

A central goal of systems biology is to predict the downstream effects of activating or inactivating a gene. High-throughput assays now make it possible to perturb many genes in parallel and measure the corresponding transcriptomic response. Because these assays are costly and the downstream effects of altering a gene are condition-specific, efforts are underway to build "virtual cell" models. Many leading models combine prior biological knowledge with Perturb-seq screens to predict unseen perturbations. However, the extent to which these models performance tracks agreement between prior knowledge and perturbation data has received little attention. To quantify this, we use neighborhood alignment, a model-free, per-perturbation measure of how well a perturbations neighbors in a prior-knowledge embedding match its neighbors in the Perturb-seq data. Model performance was strongly correlated with neighborhood alignment across 13 datasets and all models tested. Dataset-level performance was disproportionately driven by the best-aligned perturbations, which were enriched for established biological processes. Inspired by neighborhood alignment, we tested Nadaraya-Watson kernel regression, a one-parameter model that weights training perturbations by their similarity in the prior-knowledge embedding. It matched or outperformed five other architectures on all 13 datasets. We therefore propose Nadaraya-Watson kernel regression as a baseline for future models and neighborhood alignment as an inexpensive tool for matching knowledge sources and perturbations.

---

## 9. Learning each cells fate from unpaired single-cell snapshots with a self-coupled generative model

bioRxiv · 预印本 · 2026-12-30 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：从无配对单细胞快照预测细胞命运，并用谱系追踪和转录因子虚拟扰动检验预测，与虚拟细胞和单细胞扰动建模高度相关。
- **任务与验证范围**：输入：不同时间点的未配对单细胞测序快照 → 输出：以单个起始细胞为条件的未来状态分布与命运偏向。验证涵盖有谱系追踪的造血体系、九个时间序列中的留出细胞，以及人胰岛和斑马鱼胚胎上的适配；预训练数据以小鼠时间序列为主。各造血队列的物种及是否按细胞类型整类留出验证，摘要未说明。
- **核心方法**：scCouple 是噪声条件生成模型，可为同一细胞一次采样生成多个可能的未来状态，并通过自耦合将生成样本与真实后期细胞匹配，构造逐细胞训练目标以重新训练生成器。
- **主要发现与证据**：在谱系追踪造血数据中，自耦合将逐细胞校准信息增益从 −0.011 提高至 0.133 纳特（已发表生成模型最高为 0.067）；对未见祖细胞，预测命运偏向与克隆命运偏向的相关系数为 0.53–0.59，高于已发表生成模型和 Waddington-OT 的 0.29–0.38。在未纳入预训练的独立造血队列中，信息增益较已发表生成模型高 0.104–0.147 纳特；在九个时间序列的已观测时间点上，留出细胞的能量距离为最佳已发表模型的 1/6–1/44。
- **可借鉴点（研究建议）**：对我的研究，可借鉴其区分群体拟合与个体预测的验证思路：除报告总体性能外，单独检验模型能否预测同一增强子在不同细胞类型间的活性差异。
- **迁移边界**：原任务是从未配对的时间快照推断单细胞命运分布，不是从 DNA 序列或虚拟表观遗传特征预测游离型增强子活性；人胰岛和斑马鱼胚胎结果支持特定体系中的适配，但不证明未见细胞类型上的增强子预测泛化，也不提供关于 padding 影响的直接证据。
- **阅读时核实**：自耦合生成样本与后期观测细胞时，采用什么匹配代价和约束来确定每个起始细胞的训练目标？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.20.775667v1) · [DOI](https://doi.org/10.64898/2026.12.20.775667)

作者：Qiu, M., Zhang, R., Xu, Y. et al. (9 authors)
来源标注的末位/通讯作者：Tianlong Chen
机构：University of North Carolina at Chapel Hill

### 英文摘要

Predicting cell fate is central to biology, yet sequencing destroys cells, leaving unpaired snapshots. Generative models match populations, which stay unchanged when cells swap predicted futures, so population objectives do not identify individual cell fates. Here we introduce scCouple, a generative model whose learned dynamics take noise as input so one cells samples branch across fates in one step. To train it without lineage barcodes, self-coupling matches the models own samples to observed later cells and retrains the generator on the resulting per-cell targets. In lineage-traced haematopoiesis, equally accurate population models differed in per-cell information, and self-coupling raised calibrated information gain from -0.011 to 0.133 nats (published generative models, at most 0.067). For unseen progenitors in this cohort, scCouple followed clonal fate bias more closely than published generative models and Waddington-OT (correlation, 0.53-0.59 versus 0.29-0.38). On an independent haematopoietic cohort excluded from pretraining, scCouple surpassed every published generative model by 0.104-0.147 nats while avoiding their 83-100% single-fate collapse across all three cohorts. Predicted fate bias matched clonal gene rankings best across all external baselines (rank correlation, 0.72 versus 0.41-0.56), and in silico perturbations of all seven transcription factors with experimentally established roles shifted predicted fate bias in the established directions. Across nine time courses, pretrained scCouple predicted held-out cells at observed time points with energy distances 6-to 44-fold below the best published model. A small adapter on a frozen backbone pretrained mostly on mouse time courses surpassed the best fully trained published models on human islets and zebrafish embryos. Learning per-cell targets from unpaired snapshots could extend single-cell fate mapping to systems that cannot be barcoded.

---

## 10. UTR-CoMap: context-aware joint modeling of translation and stability for rational mRNA design

bioRxiv · 预印本 · 2026-12-29 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：这是与增强子预测相邻的序列到功能建模工作，其内源数据与合成报告数据的联合训练可为 episomal 增强子活性预测提供方法参考，但预测对象是 UTR 介导的翻译与稳定性。
- **任务与验证范围**：非翻译区（UTR）序列及其编码区背景 → 核糖体负载、翻译效率和 mRNA 半衰期；整合人和小鼠的内源转录组数据与合成报告实验数据。评估覆盖 78 个人类和 68 个小鼠细胞情境，并在独立合成构建体上验证了固定编码区背景下单个及组合 UTR 变体的预测；具体细胞类型及是否留出未见细胞类型进行验证，摘要未说明。
- **核心方法**：采用整合内源转录组与合成报告实验监督的多任务深度学习框架，联合建模三种表型，并通过读出适配迁移到独立合成构建体。
- **主要发现与证据**：联合学习在 94%（73/78）的人类细胞情境和 99%（67/68）的小鼠细胞情境中改善了翻译效率预测，合成数据监督则主要改善半衰期预测。经读出适配后，模型在独立合成构建体的翻译和半衰期预测上均优于已有基线；两款已上市疫苗的 5′ UTR 在筛选中排名靠前，但这不是对新候选的前瞻性实验验证。
- **可借鉴点（研究建议）**：可借鉴其分解监督贡献的思路，在增强子活性预测中分别消融多任务监督和虚拟表观遗传特征，检验两者是否提供互补信息；这是待验证的研究建议。
- **迁移边界**：原任务预测的是编码区背景下 UTR 对转录后表型的影响，而非 DNA 增强子在游离型报告体系中的活性；固定编码区下的变体验证和多细胞情境评估均不能证明对未见细胞类型的泛化，摘要也未提供关于预训练基因组模型填充策略的证据。
- **阅读时核实**：报告翻译效率改善的 78 个人类和 68 个小鼠细胞情境中，测试情境是否按细胞类型整体留出，还是在训练已见的细胞情境内评估？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.24.776540v1) · [DOI](https://doi.org/10.64898/2026.12.24.776540)

作者：Luo, S., Cai, J., Zhang, S. et al. (9 authors)
来源标注的末位/通讯作者：Jinyan Li
机构：Shenzhen University of Advanced Technology

### 英文摘要

Designing mRNA vaccines and therapeutics requires balancing translation and RNA stability, yet identifying untranslated regions (UTRs) that support both properties within a given coding context remains challenging. Existing computational models typically decouple translation from stability or rely on single-modality data, limiting their generalizability. Here, we introduce UTR-CoMap, a unified deep learning framework that integrates endogenous transcriptomics with synthetic reporter assays to jointly model ribosome load, translation efficiency, and mRNA half-life. Joint learning improves translation efficiency prediction in 94% (73/78) of human and 99% (67/68) of mouse cellular contexts, while synthetic supervision primarily enhances mRNA half-life prediction. On independent synthetic constructs, UTR-CoMap outperforms existing baselines in both translation and half-life prediction following readout adaptation, supporting its transferability to both individual and combined UTR variants within fixed coding backgrounds. To enable actionable therapeutic design, we establish a conditional generative and multi-context screening pipeline that optimizes 5'UTRs tailored to specific antigen coding sequences, a strategy validated by the high prioritization of clinically established BNT162b2 and mRNA-1273 5'UTRs. Prioritized candidates exhibit distinct compositional preferences and substantial sequence diversity, with several local sequence features supported by independent experimental studies. Overall, UTR-CoMap bridges multi-phenotypic data integration with context-aware generative design, offering a rational, scalable foundation to accelerate mRNA vaccine development prior to experimental validation.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：12 月 30、31 日合并补扫，覆盖 12 月 27–30 日（UTC）。合并去重后 299 篇，历史去重及粗筛后评分 84 篇，推荐 10 篇。

**本次 API 用量**　本期补扫含重试，未完整记录 token 用量，无法核算费用。

[查看实际用量](https://platform.openai.com/usage) · [查看赠金余额](https://platform.openai.com/settings/organization/billing/credit-grants)
