# Paper Scout 日报 2026-12-15

共推荐 **6** 篇论文。

## 1. FusePert predicts transcriptional responses by integrating gene descriptions, prior knowledge graphs and expression profiles

bioRxiv · 预印本 · 2026-12-14 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：融合基因描述的语言模型嵌入、先验知识图谱与表达谱预测扰动转录响应，直接对应我的single-cell perturbation与virtual cell研究兴趣。
- **任务与验证范围**：输入：基因描述文本的语言模型嵌入、多个先验知识图谱、扰动表达谱 → 输出：扰动（含基因对组合）引起的转录响应预测。研究物种与具体细胞体系摘要未说明。验证范围：12 个扰动基准、与 7 个现有方法对比，并声称可泛化到留出的细胞情境与未见基因对（属跨情境/跨基因对泛化，非跨细胞类型的序列任务）。
- **核心方法**：多模态融合神经网络：以表达谱、基因描述的语言模型嵌入与多张先验知识图联合初始化基因表征，再由保留来源信息的多图 transformer 精炼，统一建模基因同时作为扰动靶点与读出两种角色。
- **主要发现与证据**：在 12 个扰动基准上，预测准确率与扰动特异性优于 7 个基线方法，并泛化到留出细胞情境与未见基因对；拟合后的注意力可重加权先验连接，导出有向响应网络与无向功能网络（摘要未给出具体性能数值）。
- **可借鉴点（研究建议）**：可借鉴其'先验图+文本嵌入+数据驱动表征'的多图融合与留出情境评估设计，探索将增强子-启动子先验调控图与序列嵌入融合以提升跨细胞类型增强子活性预测——这是对我研究的推测性建议，论文未在增强子任务上验证。
- **迁移边界**：原任务是基于基因级表达读出的扰动响应预测，与我的 DNA 序列→增强子活性任务在输入粒度（基因 vs 序列）和输出形式（表达响应 vs 活性分数）上均不同；其跨细胞情境泛化结论仅限于扰动基准，不能视为跨细胞类型增强子预测的已证明能力；摘要完全不涉及预训练基因组学模型的 padding 问题。
- **阅读时核实**：泛化到留出细胞情境时，各输入模态（基因描述嵌入、先验知识图、表达谱）的消融贡献如何——跨情境泛化主要依赖情境无关的描述/图嵌入，还是表达谱本身？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.13.773655v1) · [DOI](https://doi.org/10.64898/2026.12.13.773655)

作者：Dong, K., Zhang, S.
来源标注的末位/通讯作者：Shihua Zhang
机构：Academy of Mathematics and Systems Science

### 英文摘要

Pooled CRISPR screens measure transcriptional responses to thousands of perturbations, yet exhaustive profiling across genes, gene pairs and cellular contexts remains prohibitive. Most perturbation prediction methods model genes as targets or readouts, but rarely in both roles, and often use descriptions or prior graphs in isolation. Here we present FusePert, a neural network framework that models each gene in both roles by jointly integrating expression profiles, language-model embeddings of gene descriptions and multiple prior knowledge graphs. These embeddings initialize the representations, which a provenance-preserving multi-graph transformer refines by integrating complementary prior graphs. Across 12 perturbation benchmarks, FusePert outperforms seven existing methods in prediction accuracy and perturbation specificity and generalizes to held-out cellular contexts and unseen gene pairs. Beyond prediction, the fitted attention reweights prior connections and yields directed response and undirected functional networks that link perturbation targets to downstream programs. FusePert thus provides a unified framework for predicting and interpreting perturbation responses, showing how gene descriptions and prior graphs can be combined toward virtual-cell models.

---

## 2. Macro, a virtual cell model for predicting perturbation responses across cellular contexts

arXiv · 预印本 · 2026-12-14 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：构建跨细胞系预测扰动响应的virtual cell模型，直接命中我的virtual cell与single-cell perturbation研究兴趣。
- **任务与验证范围**：输入：目标基因敲低扰动 + 其他细胞系中同一扰动的实测响应先验 + 受体细胞系基线表达谱 → 输出：该扰动在新细胞系中的转录响应（响应方向、显著基因集、幅度，幅度经独立校准步骤）。物种/体系：人，6 个细胞系（含 Jurkat、K562、HCT116、HepG2），7 个筛选、约 1068 万细胞。验证范围：明确跨细胞类型——4 个留出细胞系上与 9 个方法对比，另有 Jurkat 1357 靶点、HepG2 121 靶点等子实验。筛选数据集名称与扰动检测平台摘要未说明。
- **核心方法**：虚拟细胞模型 Macro：将源细胞系对同一扰动的实测响应作为先验，与以受体细胞系基线表达谱为条件的基因级预测相融合，再单独校准响应幅度（先验融合 + 基线条件预测 + 幅度校准的迁移范式，非序列深度学习模型）。
- **主要发现与证据**：跨 4 个留出细胞系、9 方法对比中，Macro 在方向保真度、显著基因覆盖、归一化 MAE 三项均排名第一；310 个敲低产生的 47,681 个靶点-读出基因对中 86.4% 仅在单一细胞系达到效应阈值（0.26% 在两系中符号相反），证明扰动响应高度细胞系特异；HepG2 上多源 Macro 方向保真度 0.6163 优于 K562 直接迁移的 0.3884；幅度校准提升综合得分，但匹配校准下加入学习预测无明确额外增益。
- **可借鉴点（研究建议）**：其「源上下文实测先验 + 受体细胞基线状态」的跨上下文迁移框架，可启发我在跨细胞类型增强子活性预测中把虚拟表观遗传特征类比为先验、与目标细胞类型的基线状态（如表达或染色质可及性）结合；其量化上下文特异性的分析方式（单系达标比例、符号翻转比例）也可用于度量增强子活性的细胞类型特异性——此为对我研究的推测，论文本身未涉及增强子或序列模型。
- **迁移边界**：原论文任务为扰动后转录响应预测，输入含实测扰动响应先验与基线表达谱，输出为基因级响应，与我的 DNA 序列→增强子活性（sequence-to-function）任务在数据模态、输出对象上均不同；其跨细胞系泛化结论建立在扰动响应空间，不能当作序列→增强子活性跨细胞类型泛化的证据；摘要完全不涉及序列模型、增强子调控元件或 padding。另外「学习预测在匹配校准下无明确增益」仅在其特定设定下成立，不宜外推为学习组件普遍无用。
- **阅读时核实**：九方法对比中其余基线是否同样获得跨细胞系实测先验与幅度校准——即 Macro 的领先究竟来自学习模型本身，还是主要来自先验融合与校准这两个非学习组件？摘要已提示匹配校准下学习预测无明确增益，需在原文核实消融实验与基线的先验访问设定是否对等。

[原文](https://arxiv.org/abs/2612.21315)

作者：Youcheng Li, Zijie Liu, Guandu Wu, Teng Wang, Zhenchao Tang, Binbin Su, Liwei Wang
机构：当前 API 未提供机构信息

### 英文摘要

A gene knockdown can leave a recognizable transcriptional signature across cell lines even when different downstream genes respond. Predicting which of these changes will persist in a new cellular context is a central challenge for virtual cells. We developed Macro, a virtual cell model that combines measured responses to the same perturbation in other cell lines with gene-level predictions informed by the recipient cell line's basal expression profile. A separate step calibrates response magnitude. We evaluated Macro using seven screens comprising approximately 10.68 million cells across six human cell lines. On 1,357 Jurkat targets, the gap in perturbation discrimination between models trained on HCT116 alone and on five cell lines narrowed by 93% when both had access to the same prior measurements. Across 310 knockdowns in Jurkat and K562, 47,681 target-readout gene pairs reached the effect threshold in at least one line. Of these, 86.4% reached it in only one line, whereas 0.26% reached it in both lines with opposite signs. Across four equally weighted held-out cell lines, Macro ranked first among nine methods in direction fidelity, significant-gene reach and normalized mean absolute error. On 121 HepG2 targets, multi-source Macro achieved higher direction fidelity than direct transfer from K562 (0.6163 versus 0.3884) but lower perturbation discrimination. In a separate comparison with the measured response fixed for each target, amplitude calibration improved the composite score. Adding the learned prediction under matched calibration yielded no clear additional gain. Distinguishing perturbation identity from downstream effects may help prioritize which responses to verify in disease-relevant cells when evaluating therapeutic targets.

---

## 3. Distribution-Constrained Optimization for Reliable ML-Guided 5'UTR Sequence Design

bioRxiv · 预印本 · 2026-12-14 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：ML引导的5'UTR序列设计与序列到功能预测，核心讨论OOD信任域、嵌入空间KNN距离与DNA语言模型伪困惑度（PPPL）作为分布外度量，与我的增强子设计及基因组基础模型评估工作高度相关。
- **任务与验证范围**：输入：5'UTR 核酸序列；输出：翻译效率预测（MRL）以及经分布约束的 GA 序列设计结果。物种/细胞体系：摘要未说明。验证范围：仅限预测器精度已被验证的训练分布内（信任域），摘要未说明是否跨细胞类型验证，且作者明确声明其 reliable 仅指分布内、不保证湿实验实测表现。
- **核心方法**：在 MRL 预测器的嵌入空间中以 KNN 距离作为 OOD 分数划定信任域，并将其作为遗传算法的硬约束实现分布约束优化，同时对比 PPPL、外推护栏、参考序列相似性与 RNAplfold 结构可及性等约束策略。
- **主要发现与证据**：对小词表的核酸序列，伪困惑度（PPPL）无法区分分布内外，而嵌入空间 KNN 距离是有效 OOD 分数，且仅用无标注天然 UTR 即可定义信任域；无约束 GA 最终代 72–96% 的候选越出信任域（self-KNN p95），KNN 硬约束在保持预测 MRL 不降的前提下将全部候选留在域内，并比事后过滤多产出约 4.3 倍可选低风险候选；外推护栏与相似性约束附带抑制 OOD，可及性作为次级目标则不抑制 OOD。
- **可借鉴点（研究建议）**：（对本人研究的推测性建议，非论文已证结论）PPPL 在小词表核酸序列上失效提示：我用预训练基因组学模型做增强子活性预测或评估 padding 影响时，以伪困惑度衡量序列相对预训练分布的偏离可能不可靠，可考虑改用模型嵌入空间的 KNN 距离刻画测试增强子（含 padding 后序列）的分布偏移，但需自行验证。
- **迁移边界**：原论文任务是 5'UTR 的 MRL 预测与 GA 序列设计，我的任务是 DNA 增强子活性预测与 padding 效应评估：PPPL 失效结论基于特定编码器+LM 头与 5'UTR 序列，能否推广到其他预训练 DNA 模型、更长的增强子序列未经验证；KNN 信任域方法面向优化/设计而非纯预测任务，摘要亦未提供跨细胞类型或跨任务泛化证据，迁移到增强子场景需自行验证。
- **阅读时核实**：论文是否给出经验证据表明落在 KNN 信任域内的候选其 MRL 预测误差确实显著低于域外候选（如 held-out 或 MPRA 实测数据）？摘要明确 reliable 仅指分布内而非实测性能保证，这一支撑关系是该方法成立与否的关键，需在原文核实。

[原文](https://www.biorxiv.org/content/10.64898/2026.08.03.742388v1) · [DOI](https://doi.org/10.64898/2026.08.03.742388)

作者：Yamaguchi, R., Mori, C., Inoue, S.
来源标注的末位/通讯作者：Ryohei Yamaguchi
机构：AGC Inc

### 英文摘要

The 5' untranslated region (5'UTR) shapes translation initiation, so its design is central to mRNA therapeutics and to improving protein-production cell lines. Deep-learning models that predict translation efficiency, measured as mean ribosome load (MRL), from the 5'UTR sequence have been combined with genetic algorithms (GAs) for sequence optimization. However, optimizing against a model trained on offline data risks reward hacking that exploits the model's estimation error outside the training distribution, yielding sequences that score highly in prediction yet fail to perform in the wet lab. Yet for 5'UTR design, few studies have systematically examined which region should be treated as untrustworthy (the definition of out-of-distribution, OOD) or which constraints keep the search away from it. We present a constrained optimization that keeps candidates within a trust region where the predictor's validated accuracy holds; here "reliable" denotes keeping candidates within the training distribution over which prediction has been validated, not a guarantee of measured performance. As the OOD score, we compare the k-nearest-neighbor (KNN) distance in the predictor's embedding space against a pseudo-perplexity (PPPL) from the encoder and LM head, and show that for nucleotide sequences--whose vocabulary is small--PPPL fails to separate in- vs out-of-distribution, whereas the KNN distance is an effective OOD score that can define a trust region even from unlabeled native UTR sequences. Using the KNN distance as a hard GA constraint keeps all candidates inside the trust region while maintaining predicted MRL: under unconstrained optimization most final-generation candidates (72-96% across seeds) left the trust region (self-KNN p95), whereas the hard constraint holds predicted MRL at the unconstrained level and yields about 4.3x more selectable low-risk candidates than post-hoc filtering of the unconstrained output. Comparing an output extrapolation guard, reference-sequence similarity and structural accessibility (RNAplfold), we find that the guard and the similarity constraint also suppress OOD as a side effect, whereas making accessibility a secondary objective broadens the search without suppressing OOD.

---

## 4. Phased population learning maps context-dependent regulatory effects

bioRxiv · 预印本 · 2026-12-14 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：将学习调控语法的序列模型与群体尺度相位基因型依赖建模结合，绘制背景依赖的顺式调控效应，直接属于调控基因组学与变异效应预测（AlphaGenome一类问题）。
- **任务与验证范围**：输入：跨 1,011 物种的进化序列上下文 + 物种内相位二倍体基因型 → 输出：以单倍型背景为条件的顺式调控效应估计与变异优先级排序。物种体系：预训练覆盖 1,011 物种，评估在鸡与牛的畜禽群体。验证：染色质注释与报告基因实验支持变异优先级；等位基因替换模拟与相位等位基因特异性表达的方向一致性检验。细胞类型/组织层面摘要未说明，未见跨细胞类型验证的表述。
- **核心方法**：ZooGenome 两阶段框架：先跨 1,011 物种预训练进化序列上下文（序列模型学习调控语法），再学习物种内相位基因型间的依赖（群体模型），将序列语法与群体等位效应整合为背景条件化的效应估计。
- **主要发现与证据**：受控比较显示序列上下文、群体预训练与队列适配提供互补信息，对低顺式遗传力或弱边际关联的基因尤甚；鸡、牛上等位基因替换模拟识别出随局部单倍型变化的目标效应，多数可评估的目标-背景对在相位等位基因特异性表达中方向一致。摘要未给出具体性能数字，且作者明确声明不将因果归因于单个背景变异。
- **可借鉴点（研究建议）**：（推测性建议）「调控效应是等位基因在序列背景下的条件属性」这一视角提示我可系统检验增强子活性预测对侧翼序列/padding 长度的敏感性，其「跨物种预训练+物种适配」两阶段设计也可迁移到增强子模型——此为我的推测，论文未证明。
- **迁移边界**：原论文任务为畜禽群体相位基因组上的变异调控效应估计，与我的 DNA 序列→增强子活性/虚拟表观遗传特征预测任务不同；论文未研究 padding，摘要未说明跨细胞类型验证，其「背景依赖」指遗传单倍型背景而非模型输入上下文长度，故仅范式与思路层面可迁移，跨任务与跨细胞类型泛化均未证明。
- **阅读时核实**：模型中「背景」以多大的单倍型/序列窗口编码，效应估计对窗口（上下文）长度是否敏感，原文是否报告了相应的消融或敏感性分析？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.14.773761v1) · [DOI](https://doi.org/10.64898/2026.12.14.773761)

作者：Wei, L., Zhai, C., Su, X. et al. (26 authors)
来源标注的末位/通讯作者：Yuzhe Wang
机构：State Key Laboratory of Animal Biotech Breeding, College of Biological Sciences, China Agricultural University; National Research Facility for Phenotypic and Ge

### 英文摘要

Genetic variants are commonly assigned a single regulatory effect, although they are inherited within phased haplotypes and may act differently across genetic backgrounds. Sequence models learn regulatory grammar from DNA, whereas population models estimate average allelic effects, but their integration across phased genomes remains limited. Here we show that learning phased population genomes can resolve background-dependent cis-regulatory effects. ZooGenome first learns evolutionary sequence context across 1,011 species and then learns species-specific dependencies among phased genotypes. Controlled comparisons showed that sequence context, population pretraining and cohort adaptation contributed complementary information, particularly for genes with low cis heritability or weak marginal associations. Surrogate-based attribution prioritized less linkage-redundant variants supported by chromatin annotations and reporter assays. Across chicken and cattle, in silico allele substitutions identified target effects that varied across local haplotypes, and most evaluable target-background pairs showed concordant shifts in phased allele-specific expression. These analyses do not assign causality to individual background variants, but show that regulatory effects can be estimated as conditional properties of alleles within phased genomes. Population-scale diploid learning therefore provides a route from population-average variant scores to context-resolved regulatory maps.

---

## 5. EPPT: Combining foundation models with database knowledge to predict the cellular effect of chemical perturbations

bioRxiv · 预印本 · 2026-12-14 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：将单细胞基础模型与数据库生物先验融合以预测化学扰动后的基因表达变化，直接命中我对单细胞扰动预测与基础模型的兴趣
- **任务与验证范围**：输入：化学扰动（药物/暴露组）信息与细胞类型信息，结合数据库生物学先验知识与单细胞基础模型；输出：单细胞中扰动后的基因表达水平变化。研究体系为单细胞层面，具体物种与细胞类型摘要未说明。验证范围为跨不同细胞环境的未见药物（unseen drug）扰动预测，与机器学习基线及既有/当前最优化学扰动预测方法比较；具体数据集划分与量化指标摘要未说明。
- **核心方法**：EPPT 是一个细胞类型与扰动感知的模型融合可训练框架（对单细胞基础模型进行后训练/post-training），将数据库生物学先验知识与基础模型融合以预测单细胞基因表达变化。
- **主要发现与证据**：EPPT 在不同细胞环境下的未见药物扰动预测中达到 SOTA，超越机器学习基线及既有与当前最优化学扰动预测方法（摘要未给出具体性能数字）；其归因分析为考察成组扰动信息如何贡献于预测的基因表达响应提供了概念验证。
- **可借鉴点（研究建议）**：可借鉴其「预训练基础模型＋外部数据库先验融合/后训练」范式，考虑将表观基因组数据库知识作为先验注入预训练基因组学模型，辅助跨细胞类型增强子活性预测——这是针对我研究的推测性建议，论文并未在 DNA 序列或增强子任务上验证该范式。
- **迁移边界**：原论文任务为化学扰动→单细胞基因表达变化，模型底座是单细胞（转录组）基础模型；与我的 DNA 序列→增强子活性 sequence-to-function 任务在输入模态、模型底座与预测对象上均不同。其「跨不同细胞环境」的泛化结论仅针对扰动响应预测，不能外推为跨细胞类型增强子活性泛化的证据；论文未涉及序列 padding 问题，padding 影响需在我的任务中另行评估。
- **阅读时核实**：EPPT 中数据库先验知识具体以何种机制（特征拼接、adapter、检索增强还是损失约束）与基础模型融合，该融合是否与特定单细胞基础模型架构绑定、能否在概念上迁移到 DNA 序列基础模型？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.11.773245v1) · [DOI](https://doi.org/10.64898/2026.12.11.773245)

作者：Daw, R. H., Rattray, M.
来源标注的末位/通讯作者：Magnus Rattray
机构：The University of Manchester

### 英文摘要

Accurate prediction of the cellular response to chemical perturbation is an open problem. Methods, ranging from task-specific methods to fine-tuned single cell foundation models (FMs), have seen increasing success but continue to inaccurately infer gene expression following perturbation. Biological priors can improve perturbation response prediction, yet their integration with single cell FMs remains underexplored. The Exposome, the sum of environmental exposures an individual experiences over their life-course, poses a complex prediction challenge as it encapsulates multifactorial, dose varying, and temporarily sensitive chemical perturbations. Despite this, cellular chemical exposure lends itself towards perturbation modelling techniques. Here we introduce Exposome Perturbation Post-Trainer (EPPT), a cell type and perturbation-aware model-fusion trainable framework designed to predict gene expression level changes in single cells. Our results show that EPPT delivers state-of-the-art unseendrug perturbation prediction across distinct cellular contexts, surpassing machine learning baselines as well as established and current state-of-the-art chemical perturbation prediction methods. EPPT's attribution analysis provides a proof of concept for examining how grouped perturbation information contributes to predicted gene expression responses. Together, EPPT provides a computational foundation for future single cell studies of the chemical exposome, with the potential to identify exposure-associated genes and cellular responses for experimental investigation.

---

## 6. Multimodal dissection of the γ-globin promoters identifies mechanisms of fetal hemoglobin reactivation

bioRxiv · 预印本 · 2026-12-14 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：用BPNet sequence-to-function模型结合MPRA和碱基/引物编辑饱和诱变解析γ-globin启动子调控语法，与我的增强子活性预测和调控语法建模相关，但主体是实验工作。
- **任务与验证范围**：输入：HBG1/HBG2 启动子区经密集碱基编辑（腺嘌呤编辑与双碱基编辑）产生的变异（内源等位基因及 guide 关联编辑传感序列）；输出：变异水平对 γ-globin 表达的效应及启动子调控语法。体系：人红系报告细胞系，验证延伸至原代人 CD34+ HSPC 分化的红系细胞。验证手段包括 MPRA、BPNet 序列-功能建模与引物编辑饱和突变；是否跨细胞类型泛化摘要未说明（仅红系语境）。
- **核心方法**：以密集碱基编辑饱和突变筛选为核心（CRISPR-Millipede/Centipede 估计变异水平效应），结合 MPRA、BPNet 序列到功能建模与引物编辑饱和突变的多模态调控语法解析。
- **主要发现与证据**：在远端 BCL11A 结合位点，饱和突变富集出'创建 GATA1 识别序列同时破坏 BCL11A 抑制位点'的等位基因；两个 GATA1 安装设计在 CD34+ HSPC 分化红系细胞中产生 37.4–62.3% 的胎儿血红蛋白（对照 11.7%）。
- **可借鉴点（研究建议）**：其 in-situ / ex-situ / in-silico 三模态交叉验证框架可借鉴：饱和突变数据可作为序列-功能模型（BPNet 类）的基准与验证集，模型归因或可指导理性设计——这是对我研究的推测性建议，论文本身未涉及增强子活性预测或 padding 问题。
- **迁移边界**：原论文任务是特定启动子（HBG1/2）的变异效应解析，局限于红系细胞，并非跨细胞类型增强子活性预测；BPNet 在此为位点局部的 TF 结合/可及性建模，未涉及预训练基因组学模型、padding 策略或跨任务泛化，这些均不能视为已证明可迁移到我的任务。
- **阅读时核实**：BPNet 模型是仅用于事后归因解释，还是实际驱动了 GATA1 安装设计的筛选？需核实其训练数据范围（位点局部 vs 全基因组）、输入序列长度与截断/补齐处理细节，以及模型预测是否被 MPRA 或编辑实验独立验证。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.10.773162v1) · [DOI](https://doi.org/10.64898/2026.12.10.773162)

作者：Becerra, B., Wu, T., Patel, Z. M. et al. (25 authors)
来源标注的末位/通讯作者：Luca Pinello
机构：Massachusetts General Hospital/ Harvard Medical School

### 英文摘要

Natural variants associated with hereditary persistence of fetal hemoglobin (HPFH) in the HBG1 and HBG2 promoters have identified regulatory sequences that reactivate {gamma}-globin. Therefore, comprehensively interrogating the effects of individual variants across these promoter sequences could define the regulatory logic that governs {gamma}-globin reactivation. To resolve the effects of individual substitutions, we combined dense adenine and dual base-editing mutagenesis in a human erythroid reporter line with two variant-level analyses. We have developed CRISPR-Millipede and CRISPR-Centipede to estimate variant-level effects from edited endogenous alleles and guide-linked editing sensor sequences, respectively. From the primary hits of the base-editor screens, we have performed follow-up massively parallel reporter assays (MPRA), BPNet sequence-to-function models of transcription factor binding and accessibility, and prime-editing saturation mutagenesis to further dissect the regulatory grammar of functional sites. At the distal BCL11A binding site, endogenous prime-editing saturation identified enrichment of alleles that create a GATA1 recognition sequence while altering the repressor BCL11A site. Two GATA1-installing designs produced 37.4-62.3% fetal hemoglobin (HbF) in erythroid cells differentiated from primary human CD34+ HSPCs, compared with 11.7% in the control. Altogether, we demonstrate how in-situ, ex-situ, and in-silico mutagenesis approaches can uncover the regulatory grammar of the HBG1 and HBG2 promoters and resolve distinct routes to {gamma}-globin reactivation.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-12 00:00, 2026-12-15 00:00) UTC；抓取 arxiv 29/biorxiv 115/pubmed 30 → 粗筛 40 篇 → LLM 选中 6 篇；arXiv 独立窗口 [2026-12-12 00:00, 2026-12-15 00:00) UTC
