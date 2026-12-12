# Paper Scout 日报 2026-12-12

共推荐 **10** 篇论文。

## 1. ReporterNet reveals sequence features underlying reporter assay differences and regulatory variant effects

bioRxiv · 预印本 · 2026-12-10 · 相关性 9/10

**研究关联：当前课题直接相关**

- **为什么值得看**：ReporterNet 预测 episomal MPRA 报告基因活性并解析不同 assay 设计（episomal/慢病毒/STARR）的序列特征差异，直接命中我'预测 episomal 增强子活性'的当前项目。
- **任务与验证范围**：输入 DNA 序列 → 输出报告实验测得的调控活性；体系为人 K562 细胞的四种数据（episomal MPRA、lentiviral MPRA、全基因组 STARR-seq、ATAC-STARR-seq）；验证限于 K562 内跨实验一致性比较、fine-mapped 红细胞性状变异富集及向小规模报告库（含 STR panel）的迁移；摘要未说明跨细胞类型或跨物种验证
- **核心方法**：可解释卷积神经网络 ReporterNet，按各报告实验分别训练以预测序列活性，并支持以 ChromBPNet（染色质可及性模型）权重初始化实现预训练迁移
- **主要发现与证据**：各实验模型预测准确，且在重叠区域上模型间一致性高于实验测量本身；可解释性分析显示实验设计决定 motif 偏好（上游插入 MPRA 偏启动子 motif，3'-UTR STARR-seq 富集抑制性 motif 及 TSS 下游因子贡献）；变异富集强度排序为 ChromBPNet 可及性模型 > MPRA 模型 > STARR-seq 模型；ChromBPNet 权重初始化提升小库预测并捕捉 AAAC/GTTT 重复拷贝数对表达的非线性效应
- **可借鉴点（研究建议）**：推测可用染色质可及性预训练模型权重初始化我的游离型增强子活性/虚拟表观遗传预测模型，在训练数据有限时或有益——这是需我自行验证的假设，论文仅在 K562 报告实验任务上给出证据
- **迁移边界**：原论文任务是 K562 单一细胞系的报告实验活性预测与跨实验设计比较，我的任务是跨细胞类型增强子活性/虚拟表观特征预测及预训练模型 padding 影响评估；ChromBPNet 初始化收益与'模型比实验更一致'均未在跨细胞类型或我的任务设定下验证，摘要亦未涉及 padding 处理；跨实验 motif 偏好差异提示'增强子活性'的定义依赖实验语境（游离/整合/染色质背景），迁移结论时需谨慎
- **阅读时核实**：ChromBPNet 权重迁移到 ReporterNet 的具体实现：两者结构如何兼容、输入长度与序列 padding 如何对齐、迁移了哪些层，以及小库性能提升是否有随机初始化对照消融——这与我关注的 padding 影响直接相关，需在原文核实

[原文](https://www.biorxiv.org/content/10.64898/2026.12.09.772770v1) · [DOI](https://doi.org/10.64898/2026.12.09.772770)

作者：Chen, Z., Kundaje, A.
来源标注的末位/通讯作者：Anshul Kundaje
机构：Stanford University

### 英文摘要

High-throughput reporter assays measure the regulatory activity of DNA sequences, yet different assay designs often yield divergent readouts for the same sequence. We developed ReporterNet, an interpretable convolutional neural network, to identify the sequence features underlying these differences across four K562 datasets: episomal massively parallel reporter assay (MPRA), lentiviral MPRA, whole-genome self-transcribing active regulatory region sequencing (STARR-seq), and ATAC-STARR-seq. Models trained separately on each assay accurately predicted reporter activity and agreed more closely across overlapping genomic regions for most assay pairs than the experimental measurements themselves, yet model interpretation revealed distinct motif preferences. Upstream-insert MPRA models emphasized promoter-associated motifs, whereas 3'-UTR STARR-seq models recovered more repression-associated motifs and stronger contributions from factors binding downstream of transcription start sites. Although MPRA models closely matched ChromBPNet chromatin accessibility models in motif recovery and effect sizes, accessibility models achieved stronger enrichment for fine-mapped red blood cell trait variants among top-scoring predictions than MPRA models, which in turn outperformed STARR-seq models. Initializing ReporterNet with ChromBPNet weights improved prediction on smaller reporter libraries, including short tandem repeat (STR) panels, and captured nonlinear effects of AAAC/GTTT repeat copy number on expression. ReporterNet links assay design and library choices to learned sequence features, providing a unified framework for comparing regulatory activity and variant predictions across functional assays.

---

## 2. Task Adaptation Preferentially Improves Shared Regulatory-Effect Prediction in Genomic Language Models

arXiv · 预印本 · 2026-12-09 · 相关性 9/10

**研究关联：当前课题直接相关**

- **为什么值得看**：系统评估 DNABERT-2/NT 等基因组语言模型在定量增强子活性（DeepSTARR）及跨细胞类型共享 vs 特异调控效应上的任务适应收益，同时命中我两个 active projects。
- **任务与验证范围**：输入：DNA序列（含实测突变/扰动序列）与预训练gLM表示；输出：序列分类、定量增强子活性（DeepSTARR）、突变效应、跨细胞共享vs细胞特异调控效应。体系：果蝇（DeepSTARR发育/管家增强子）与人HepG2、K562。验证范围：跨细胞类型（HepG2与K562共享/特异效应对比）、四种backbone（DNABERT-2、NT-100M、GENERATOR-v2、HyenaDNA）及六种backbone-seed组合；数据集规模与padding处理摘要未说明。
- **核心方法**：对预训练基因组语言模型（DNABERT-2、NT-100M等）进行任务适应（微调），在逐级严格的任务层级上与强冻结控制（反补平均、多层表示、非线性读出、显式k-mer特征）系统对比。
- **主要发现与证据**：匹配DeepSTARR协议下，全量适配相对最强冻结混合基线将Pearson相关从0.542提升至0.677（发育增强子）、从0.609提升至0.773（管家增强子）；全部六种backbone-seed组合中，适配对HepG2/K562共享突变效应的增益大于对细胞特异差异的增益（DNABERT-2证据最强，NT-100M方向一致但较弱，另两个backbone复现）；细胞特异效应预测仍显著更难。
- **可借鉴点（研究建议）**：（推测性建议，非论文结论）我的跨细胞类型增强子活性预测可借鉴其'共享vs细胞特异'分层评估框架，按细胞类型拆分报告性能而非依赖聚合指标；其强冻结控制基线设计也可作为我评估padding影响的对照实验范式。
- **迁移边界**：原论文任务为DeepSTARR定量活性与MPRA式突变效应预测（果蝇+仅HepG2/K562两细胞类型），非虚拟表观遗传特征预测，摘要未涉及padding处理；'共享效应增益更大'仅在突变效应任务和两个细胞类型上验证，不能当作跨任务或跨更多细胞类型泛化的已证明结论迁移到我的序列/增强子/padding研究。
- **阅读时核实**：'共享'与'细胞特异'效应的操作性定义与划分标准（是否基于两细胞类型突变效应的相关性或差值阈值），以及不对称增益是否可能部分源于共享效应本身效应量更大、更易预测，而非任务适应对共享调控信息的特异性改善。

[原文](https://arxiv.org/abs/2612.15732)

作者：Nirjhor Datta, Adnan Arefeen, Swakkhar Shatabda, M Sohel Rahman
机构：当前 API 未提供机构信息

### 英文摘要

Task adaptation often improves genomic language models (gLMs), but aggregate benchmark gains do not reveal which biological predictive capabilities improve. We evaluate DNABERT-2 and NT-100M through a progressively stricter hierarchy: sequence classification, quantitative enhancer activity, experimentally measured sequence perturbations, and regulatory effects shared across cellular contexts versus those that differ between them. We compare adaptation with sequence-only models and strong frozen controls incorporating reverse-complement averaging, multilayer representations, nonlinear readouts, and explicit $k$-mer features. Under a matched DeepSTARR protocol, full adaptation improves Pearson correlation from $.542$ to $.677$ for developmental enhancers and from $.609$ to $.773$ for housekeeping enhancers relative to the strongest frozen hybrid. Adaptation also improves prediction of measured Drosophila and human mutation effects, including effects centered within the same parent enhancer, although gains vary across backbones and targets. Most notably, across all six backbone seed combinations, adaptation provides a larger gain for mutation effects shared between HepG2 and K562 than for their cell-specific difference. Clustered analyses strongly support this asymmetry for DNABERT-2, while NT-100M reproduces its direction with weaker inferential support. The asymmetry persists when each cell type is adapted separately, and it replicates in two further backbones, GENERATOR-v2 and HyenaDNA. These findings show that adaptation adds biologically relevant predictive value beyond stronger frozen representations, but its benefit is concentrated in regulatory effects shared across cellular contexts;context-specific effect prediction remains substantially more difficult.

---

## 3. Multitask sequence-to-omics models learn spurious off-target effects of predictive motifs across cell contexts

bioRxiv · 预印本 · 2026-12-08 · 相关性 9/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接揭示多任务sequence-to-omics模型在跨细胞情境下学到虚假motif效应并污染反事实预测与序列设计，直击我'跨细胞类型增强子活性预测泛化'与'增强子设计'的核心问题。
- **任务与验证范围**：输入：DNA 序列（含已知 motif）→ 输出：跨细胞上下文的染色质可及性预测及 motif 反事实效应估计；物种摘要未说明；研究对象为当代单任务与多任务染色质可及性模型，验证覆盖跨细胞上下文的离靶效应检验（具体模型名单与细胞类型摘要未说明）
- **核心方法**：以序列归因+反事实扰动为评估范式，系统检验多任务与单任务 sequence-to-omics 模型中 motif 效应的因果可靠性，并提出用背景匹配的单任务模型引导反事实微调作为修正手段
- **主要发现与证据**：所有被评估的多任务模型都会在离靶细胞上下文中给已知 motif 赋予生物学上不合理的效应；诱因是训练位点跨细胞差异信号且 motif 富集的选择偏差，多任务训练放大该效应且单任务数据微调后仍残留（表征纠缠所致）；标准评估流程检测不到这些伪影；背景组成匹配的单任务模型不受影响，可用于引导反事实微调消除虚假 motif 响应且不损失预测性能（摘要未给出具体定量指标）
- **可借鉴点（研究建议）**：可借鉴其'归因+反事实扰动'评估范式，检验我的跨细胞类型增强子活性模型（尤其基于预训练模型时）是否在非目标细胞类型上产生虚假 motif 响应，并在训练集构建时排查跨细胞差异位点的选择偏差——这是针对我课题的推测性建议，论文未在增强子活性预测任务上验证此点
- **迁移边界**：原论文任务是染色质可及性模型的 motif 反事实效应可靠性检验，并非增强子活性预测或 padding 效应研究；其结论限定于特定训练位点选择条件与被评估的模型集合，能否泛化到其他模型架构、增强子活性/虚拟表观遗传特征任务、以及 padding 引入的伪影均未被证明；'背景匹配可消除虚假关联'与'反事实微调有效'也仅在其实验设置内成立
- **阅读时核实**：被评估的'当代模型'具体包括哪些，是否涵盖 Enformer/Borzoi 等大规模预训练基因组学模型，虚假 motif 效应强度是否随预训练规模或训练数据构成系统变化？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.07.772074v1) · [DOI](https://doi.org/10.64898/2026.12.07.772074)

作者：Obbad, K., Nair, S., Min, A., Daniels, K., Noble, W. S., Schreiber, J., Kundaje, A.
来源标注的末位/通讯作者：Anshul Kundaje
机构：Stanford University

### 英文摘要

Supervised deep learning sequence-to-omics models are used to decipher regulatory sequence logic, predict variant effects, and design synthetic sequences. These applications implicitly assume that a model's predicted response to changing a sequence feature reflects that feature's causal biological effect in the target cell context. Testing contemporary single-task and multitask chromatin accessibility models with complementary sequence attribution and counterfactual perturbation methods, we find that all evaluated multitask models assign biologically implausible effects to well-understood sequence motifs in off-target cell contexts. Selecting training loci that exhibit differential signal across cell contexts and are enriched for distinct sequence motifs is sufficient to induce these spurious associations; multitask training amplifies them, and they persist after fine-tuning on single-task data due to overlapping, entangled representations. Standard model evaluations miss these artifacts, which substantially distort counterfactual predictions of motif effects and can be exploited during model-guided sequence design. By contrast, single-task models trained with compositionally matched backgrounds are unaffected, and we demonstrate that these models can guide counterfactual fine-tuning of multitask models to suppress spurious motif responses without degrading predictive performance.

---

## 4. Benchmarking DNA sequence models on molecular features underlying enhancer-promoter communication

bioRxiv · 预印本 · 2026-12-09 · 相关性 9/10

**研究关联：当前课题直接相关**

- **为什么值得看**：系统评测 AlphaGenome 1/2、Cerberus 等预训练基因组基础模型在增强子活性、启动子活性与远端调控效应预测上的能力，直接命中你两个在研项目（跨细胞类型增强子活性预测、基因组基础模型评测）。
- **任务与验证范围**：输入：长上下文 DNA 序列及基因组扰动信息（CRISPRi 扰动远端元件、prime editing 序列编辑/删除）；输出：远端变异/元件对基因表达的效应预测，以及中间分子特征（增强子活性、基础启动子活性、启动子响应性、CTCF 介导效应）。物种摘要未明示（K562 暗示人源）；细胞体系：K562（模型训练数据中重度代表的细胞系）、其他细胞类型的 CRISPRi 数据集、prime editing 数据集。验证范围：含跨细胞类型比较（K562 vs 其他细胞类型），但跨类型证据不一致，泛化未被普遍证明。
- **核心方法**：机制导向的基准评测研究：利用新兴基因组扰动数据集（CRISPRi、prime editing）系统评估长上下文 DNA 序列模型（AlphaGenome 1/2、Cerberus）对远端调控效应及可分解中间分子参数的预测能力，并与简单基线模型对照。
- **主要发现与证据**：在 K562 中两个 AlphaGenome 模型均显著优于简单模型，但在其他细胞类型的 CRISPRi 数据集中仅 AlphaGenome 2 保持显著；对 prime editing 远端序列编辑的预测与实测表达效应一致性低；AlphaGenome 1 对增强子活性和基础启动子活性的预测优于启动子响应性和 CTCF 介导效应。据此作者论证：仅延长序列上下文不足以预测远端调控，模型须学习增强子/启动子序列编码的关键调控参数。
- **可借鉴点（研究建议）**：（对本人研究的推测性建议）其将端到端预测拆解为增强子活性、启动子响应性等中间特征分别评测的范式，或可迁移用于检验 padding 影响是否经由特定中间特征传导；其发现也提示预训练长上下文模型的增强子活性输出头可作为我虚拟表观遗传特征/增强子活性预测的强基线。
- **迁移边界**：原论文评测的是预训练模型对扰动效应的端到端预测，未研究 padding 策略本身，也未构建虚拟表观遗传特征预测任务；其'K562 表现好、其他细胞类型仅 AG2 显著'的结果提示预训练模型在训练代表度低的细胞类型上泛化存疑，但该结论限于其扰动效应预测任务，不能直接推论到我的增强子活性预测或 padding 影响评估；跨细胞类型泛化在其设定下也未被证明为普遍性质。
- **阅读时核实**：待核实：'增强子活性'这一中间分子特征的评测具体如何操作——使用 AlphaGenome 的哪个输出 track（是否即其虚拟染色质/转录特征头）、基于哪类基准数据（MPRA/报告基因还是 CRISPRi 扰动）、以及与 simpler models 基线在训练数据和输入序列构造上如何对齐？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.06.771727v1) · [DOI](https://doi.org/10.64898/2026.12.06.771727)

作者：Pritchard, S. K., Sheth, M. U., Gschwind, A. R., Tan, Y., Kundaje, A., Engreitz, J. M.
来源标注的末位/通讯作者：Jesse M. Engreitz
机构：Stanford University

### 英文摘要

Long-context DNA sequence models show promise at linking distal regulatory variants and enhancers to target genes. However, datasets to benchmark these capabilities are limited, and it is unclear how well these models learn molecular features known to govern enhancer-promoter communication. Here, we use newly emerging genomic perturbation datasets to evaluate the ability of recent DNA sequence models such as AlphaGenome 1, AlphaGenome 2, and Cerberus to predict the effects of distal variants and elements on gene expression, as well as key intermediate molecular features. Evaluated against CRISPR datasets of distal elements, both AlphaGenome models significantly outperformed simpler models in K562 cells, a cell line that is heavily represented in the models' training data, but the difference was significant only for AlphaGenome 2 in another CRISPRi dataset from other cell types. In CRISPR prime editing datasets measuring sequence edits or deletions, sequence model predictions of distal edits showed low concordance with measured effects on expression. Examining underlying molecular parameters, AlphaGenome 1 performed better at predicting enhancer activity and basal promoter activity than promoter responsiveness and CTCF-mediated gene expression. Together, these results suggest that predicting distal regulatory effects requires more than longer sequence context: models must also learn how the sequences in and around enhancers and promoters encode key regulatory parameters. We propose that mechanism-focused benchmarks, such as those presented here, will help to evaluate model performance, interpret model reasoning, and identify opportunities for improvement.

---

## 5. EnhancerForge: Grammar-constrained, conformal-certified, and CRISPR-deliverable engineering of human cis-regulatory elements

bioRxiv · 预印本 · 2026-12-09 · 相关性 9/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接命中增强子设计/活性预测方向：用Sei、Malinois、AlphaGenome、Borzoi等基因组基础模型作为oracle工程化人cis调控元件，与我的增强子活性预测项目和基础模型评估工作高度契合。
- **任务与验证范围**：输入：人类增强子/cis调控序列（300个增强子、≤5次编辑）、32,304个剪接变异、76个临床位点；输出：优化后的增强子编辑序列、conformal剪接风险证书及prime/base编辑方案。物种：人类；具体细胞类型体系摘要未说明（仅以祖细胞毒性作为安全约束语境）。验证范围：leave-one-oracle-out基准、161,936条已发表湿实验测量、held-out megabase区域迁移、30个患者变异的单倍型验证；系统的跨细胞类型验证摘要未说明。
- **核心方法**：以Sei/Malinois/AlphaGenome/Borzoi四个预训练序列基础模型为活性oracle，采用三阶段离散-连续混合优化器，结合paralog-exempt转录因子语法约束与split conformal风险控制的增强子序列设计框架。
- **主要发现与证据**：300个增强子（≤5编辑）上激活达30.80x（Sei oracle），优于CODA（21.65x）与Ledidi（20.68x）；held-out megabase迁移3.92x（AlphaGenome）；严格临床通过率44.7% vs 基线10.0%-25.7%；conformal剪接风险控制下held-out假阴性率0.65%（AUROC 0.910）；整体对照161,936条已发表湿实验测量验证。
- **可借鉴点（研究建议）**：（我的推测，非论文已证明结论）其leave-one-oracle-out多oracle分歧分析与conformal校准范式或可移植到我的padding研究：若padding伪影具有模型特异性，多模型分歧分解可作为量化其对增强子活性预测影响的实验设计模板。
- **迁移边界**：原论文任务为治疗导向的序列设计/编辑，终点是编辑效力与临床安全性，而非跨细胞类型增强子活性预测或模型输入处理评估；其megabase迁移属跨基因组区域泛化而非跨细胞类型泛化；摘要未涉及padding或输入长度处理，故其设计端结论与oracle可靠性发现不能直接外推到我的DNA序列预测与padding评估任务，尽管所用基础模型（如Sei）与我的研究对象重叠。
- **阅读时核实**：四个oracle（Sei/Malinois/Borzoi/AlphaGenome）的序列输入长度与padding/截断处理是否统一并经过消融验证？论文所述single-oracle reward hacking所体现的模型间分歧中，有多大比例可归因于输入处理差异（序列长度、padding）而非生物学差异？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.08.772309v1) · [DOI](https://doi.org/10.64898/2026.12.08.772309)

作者：Dutta, S.
来源标注的末位/通讯作者：Subhajit Dutta
机构：Universitatsklinikum Hamburg-Eppendorf (UKE)

### 英文摘要

Background and Objective: Editing human enhancers and three-dimensional (3D) chromatin boundaries promises programmable gene therapy, yet sequence design stalls at four coupled barriers: single-oracle reward hacking, cryptic splicing activation, CRISPR delivery and patient-haplotype limits, and progenitor toxicity. We developed EnhancerForge, an open-source computational framework addressing all four barriers jointly. Methods: EnhancerForge integrates a three-stage discrete-continuous hybrid optimizer, paralog-exempt transcription-factor grammar, gene-clustered split conformal splicing risk control, progenitor-sparing therapeutic-index optimization, and delivery-aware prime- and base-editing physics across four foundation models (Sei, Malinois, AlphaGenome, Borzoi). Evaluation used matched-budget leave-one-oracle-out benchmarks (300 enhancers), cumulative ablation with equivalence testing (TOST), hierarchical mixed-effects and generalized estimating equations, and 161,936 published wet-lab measurements. Results: Across 300 enhancers ([&le;]5 edits), EnhancerForge leads activation (30.80x Sei vs. 21.65x CODA, 20.68x Ledidi), held-out megabase transfer (3.92x AlphaGenome; 1.58x-2.02x Borzoi), and strict clinical pass (44.7% vs. 10.0%-25.7%) with zero ectopic motifs, eliminating hard-gating potency loss (13.70x vs. 13.80x, PTOST = 6.91 x 10-44). Across 32,304 splicing variants (1,719 genes), conformal calibration ( = 0.01) yields 0.65% held-out false-negative risk (86.34% sensitivity, 79.15% specificity, AUROC 0.910, PR-AUC 0.607) while flagging sparse deep-intronic strata as underpowered. Across 76 clinical loci, prime editing beats base editors 2.7-4.1-fold on joint efficacy and safety (43.4% vs. 10.5%-15.8%), therapeutic-index design spares healthy progenitors (q = 0.049), CpG-free CTCF inserts restore five of six 3D boundaries with 90.8-fold deamination resilience, and haplotype phasing achieves allele selectivity on 23 of 30 patient variants. Conclusions: EnhancerForge provides a reproducible, zero-GPU-verifiable blueprint for potent, splicing-certified, and CRISPR-deliverable cis-regulatory therapeutics.

---

## 6. How much does cell state matter for regulatory genome segmentation? A leak-free benchmark with transcriptome-weighted label baselines

bioRxiv · 预印本 · 2026-12-08 · 相关性 9/10

**研究关联：当前课题直接相关**

- **为什么值得看**：直接量化细胞状态对调控元件（增强子样/可及性元件）分割预测的影响，构建无泄漏的跨biosample留出基准并证明转录组相似度加权kNN基线超过序列模型，与我'跨细胞类型增强子活性预测'项目直接对口。
- **任务与验证范围**：输入：ENCODE v4 中 162 个完整注释 biosample（64 个本体词条）的 cCRE 注册表标签与转录组谱；输出：逐 biosample 的调控元件（enhancer-like、accessible）分割/二分类预测。物种为人类（ENCODE 体系）；验证范围明确跨细胞类型——按本体词条或整个器官留出 biosample，并采用染色体切分 + 旁系同源清洗的防泄漏设计；摘要未说明除 SegmentNT 与一个转录组条件化模型外的具体模型架构与训练细节。
- **核心方法**：构建防泄漏跨细胞类型基准（染色体切分 + 旁系同源清洗 + 按本体词条/器官留出，以词条为统计推断单元），并用不读 DNA 的基线范式（组成性先验、转录组相似度加权 kNN 投票）量化细胞状态信息在调控元件分割中的价值。
- **主要发现与证据**：完美复现注册表并集标签在单个 biosample 上仅达 term 平均 MCC 0.14（enhancer-like）/0.19（accessible）；不读 DNA 的组成性先验达 0.46/0.58，RNA kNN 在整词条留出下达 0.56/0.67（较先验 +0.10/+0.09，Holm 校正 p<0.0001），且超过细胞无关 oracle 上界（含整器官留出、同供体留出场景，转录组相似度置换后优势消失）；转录组条件化分割模型在低算力下的表观提升被 shuffled-prompt 对照模型追平。
- **可借鉴点（研究建议）**：对我研究的推测性建议：在跨细胞类型增强子活性预测的评估中，引入转录组相似度基线（RNA kNN 类）、细胞无关 oracle 上界与 shuffled 条件对照，以区分'模型真正学到序列规律'与' merely 利用细胞状态先验'——这是对其评估协议的借鉴建议，论文并未在我的任务上验证此做法。
- **迁移边界**：原论文任务是 ENCODE 注册表标签的逐 biosample 调控元件分割（MCC 评估），非连续增强子活性预测，也完全不涉及预训练模型的 padding 效应；其'转录组 kNN 优于 DNA-only 注释器'的结论限定于该分割基准与 ENCODE 标签体系，能否迁移到我的 sequence-to-function 增强子活性任务属未证明的跨任务外推；且 RNA kNN 依赖目标细胞的转录组谱，与我的纯序列输入设定存在信息量不对等，padding 问题则与本文正交。
- **阅读时核实**：待核实：RNA kNN 在推理时是否需要目标 biosample 的转录组谱（即任务实为'已知转录组→预测调控状态'而非 de novo 预测），其转录组相似度度量方式与近邻数选取细节如何——这直接决定该基线在我的纯序列增强子预测设定中是否为公平对照。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.04.771453v1) · [DOI](https://doi.org/10.64898/2026.12.04.771453)

作者：Pandey, S.
来源标注的末位/通讯作者：Saugat Pandey
机构：Furman University

### 英文摘要

Sequence-based genome annotators such as SegmentNT predict regulatory elements as if they were the same in every cell, whereas the ENCODE registry classifies each candidate cis-regulatory element separately in every biosample. Here we quantify what this mismatch costs and what a cell-aware method has to beat. We built a benchmark from 162 fully classified ENCODE v4 biosamples (64 ontology terms) that combines SegmentNT's chromosome split with a paralog-based homology purge, holds out biosamples by ontology term or by organ, and uses the ontology term as the unit of statistical inference. Genome-wide, a perfect reproduction of the registry union labels would reach a term-averaged Matthews correlation coefficient (MCC) of only 0.14 for enhancer-like and 0.19 for accessible elements in an individual biosample. Predictors that never read DNA do much better. A constitutive prior reaches 0.46 and 0.58. A similarity-weighted vote over the transcriptionally nearest profiled biosamples (RNA kNN) reaches 0.56 and 0.67 when whole ontology terms are held out, an improvement over the prior of +0.10 and +0.09 (Holm-adjusted p < 0.0001 for both channels). RNA kNN also exceeds a cell-agnostic oracle bound, which approximates the best answer that can be shared by all cell states, including when whole organs are held out. Its advantage persists when biosamples from the same donor are also held out and disappears when the transcriptome similarities are permuted. As an example of use, a transcriptome-conditioned segmentation model trained at reduced compute appeared to improve on a prompt-free model, but a model trained on shuffled prompts matched it. We release the splits, labels, predictors and evaluation code, and propose that cell-aware regulatory annotators report results against RNA kNN, the cell-agnostic oracle bound and a shuffled-prompt control.

---

## 7. High-resolution prediction and in silico mutagenesis of 3D genome structure in unseen cell types

bioRxiv · 预印本 · 2026-12-08 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：XChroma 从序列预测未见细胞类型的 3D 接触图并做 in silico 突变分析，直接属于 sequence-to-function 与跨细胞类型泛化调控预测，且与 AlphaGenome 对比。
- **任务与验证范围**：输入：DNA 序列 + 细胞类型特异性的序列到可及性预测（作为条件信息）；输出：1-kb 分辨率的 3D 接触图、E-P 环路预测及序列变异的结构效应（in silico mutagenesis）。体系：仅用小鼠胚胎干细胞 Micro-C 数据训练；验证覆盖未见的人类细胞类型、小鼠分化过程（含生殖系分化）及急性 CTCF 敲低场景，明确跨细胞类型且跨物种（小鼠→人）、无需接触图模型微调。训练数据规模与验证细胞类型数量摘要未说明。
- **核心方法**：XChroma：以 DNA 序列加预测可及性为条件、直接回归高分辨率 Micro-C 接触图的深度学习模型（具体架构摘要未说明），核心特点是仅用单一细胞类型的接触图训练即零样本泛化到未见细胞类型。
- **主要发现与证据**：仅用 mESC Micro-C 训练的 XChroma 在未见人类细胞类型和小鼠分化中准确预测 1-kb 接触图；能预测 AlphaGenome 无法预测的合成 DNA 插入所形成的 E-P 环路，并预测人类细胞中调控编辑后的结构变化；实验验证了 T (Brachyury) 位点两个调控元件的删除会降低早期 T 表达并损害生殖系分化；给定可及性变化还可预测 CTCF 急性敲低后的染色质重组。摘要未给出量化性能指标。
- **可借鉴点（研究建议）**：可借鉴其以序列预测的虚拟可及性特征作为细胞类型条件、实现零样本跨细胞类型泛化的范式，用于检验虚拟表观遗传特征在我自己的跨细胞类型增强子活性预测中的泛化能力——这是对研究的推测，论文本身未涉及增强子活性预测任务。
- **迁移边界**：原论文任务是内源性 3D 接触图/E-P 环路预测，与我的游离型增强子活性（序列功能读出）任务在输出层面不同；其跨细胞类型与跨物种泛化仅针对接触图预测得到证明，不能视为虚拟特征条件下增强子活性预测的泛化证据；摘要完全未涉及 padding 或输入窗口构造，padding 影响的结论不可从此文推断；其依赖的可及性预测器在我关注的细胞体系中的质量亦未知。
- **阅读时核实**：XChroma 的细胞类型条件化具体如何实现——可及性预测以何种形式（逐碱基虚拟特征还是窗口聚合统计）注入模型，以及模型对可及性预测误差的鲁棒性是否有量化评估？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.04.771483v1) · [DOI](https://doi.org/10.64898/2026.12.04.771483)

作者：Yan, X., Nagano, M., Weng, B., Hong, C. K. Y., Ou, F., Hansen, A. S.
来源标注的末位/通讯作者：Anders Sejr Hansen
机构：MIT

### 英文摘要

Cell types share nearly identical genomes, yet establish distinct gene expression programs partly through cell-type-specific enhancer-promoter (E-P) loops. Ultra-high-resolution 3D genome mapping requires deep sequencing of millions of cells, leaving rare developmental and disease states experimentally inaccessible. Predicting how DNA sequence changes reshape these interactions is an even greater challenge. Here we show that XChroma, trained only on mouse embryonic stem cell Micro-C, accurately predicts 1-kb-resolution 3D contact maps in unseen human cell types and across mouse differentiation without contact-model fine-tuning. Combining XChroma with cell-type-specific sequence-to-accessibility predictors enables in silico mutagenesis from DNA sequence alone in unseen cell types. XChroma predicts E-P loops formed by synthetic DNA insertions that AlphaGenome cannot, and predicts structural changes following regulatory editing in human cells. During germline differentiation, we experimentally validated the functional importance of two regulatory elements implicated by XChroma-predicted E-P loops at the T (Brachyury) locus, as their deletion reduced early T expression and impaired germline specification. XChroma also predicts chromatin reorganization following acute CTCF depletion when provided with corresponding accessibility changes. Together, XChroma enables prediction of the 3D consequences of regulatory DNA edits in unseen cell types, thereby facilitating the discovery of functionally important regulatory elements.

---

## 8. Out-of-distribution audit and post-hoc calibration of the CellGemma single-cell foundation model

bioRxiv · 预印本 · 2026-12-08 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：对单细胞基础模型CellGemma做跨队列OOD审计与事后校准，直接命中我'单细胞扰动预测'与基础模型评估两大研究兴趣。
- **任务与验证范围**：输入：单细胞基因表达数据与扰动条件（CRISPRi、化疗、抗PD-1等）→ 输出：扰动后转录响应预测。体系：人类，5个独立队列共225,517细胞、63个评估单元（iPSC、胰腺癌、卵巢癌、结直肠癌、健康器官）。验证为跨队列OOD审计，覆盖多种组织与细胞情境；摘要未说明是否涉及DNA序列层面任务或训练细节。
- **核心方法**：对基于LLM骨干的单细胞基础模型CellGemma开展预注册OOD审计（含基因标签置换、随机自一致性、残差范数等机制级内部检验），并提出零泄漏三层事后校准管线。
- **主要发现与证据**：两阶段CellGemma较Stage-1提升（+0.0422 Spearman r、Top-100方向准确率+53.51个百分点），但在域内仍落后于Population Mean-Shift（-0.1435）、Geneformer（-0.1435）与LightGBM（-0.0595），且在抗PD-1结直肠癌上出现反向相关（-0.0422）；内部审计发现低自一致性（Jaccard=0.1121）及与生命器官高表达基因的高重叠（75.00%–84.18%）；事后校准使零假设幻觉缩小81.5%、Top-50生命器官重叠降低76.65个百分点（均FDR<0.0001）。
- **可借鉴点（研究建议）**：推测其审计框架（预注册评估、置换对照、自一致性检验、事后校准）可用于审查我所用预训练基因组学模型在增强子/序列任务上是否存在类似的虚假捷径或对无效输入的钝感——此为我的推测，论文未在序列任务上验证。
- **迁移边界**：原论文对象是表达空间上的单细胞扰动响应模型（以基因为token），与我的DNA序列到增强子活性映射任务不同；其OOD失效模式与校准收益仅在5个人类单细胞队列上证明，不能视为序列模型padding效应或跨细胞类型增强子预测泛化的已证明结论。
- **阅读时核实**：三层事后校准管线的具体设计与'零泄漏'的确切定义——校准是否依赖配对的扰动前后真实表达数据作监督？若依赖，其在新细胞类型或无配对数据场景下的适用性如何？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.06.771668v1) · [DOI](https://doi.org/10.64898/2026.12.06.771668)

作者：Pham, T. L., Nguyen, D. K., Dang Dinh, P. D.
来源标注的末位/通讯作者：The Lam Pham
机构：Hanoi Medical University

### 英文摘要

Single-cell foundation models built on large language model backbones have been proposed to predict transcriptional responses to perturbations, yet their out-of-distribution (OOD) reliability remains largely untested. Here we present a preregistered OOD audit of Google DeepMind's two-stage CellGemma system (google/cellgemma-e4b plus domain-matched ExpressionDecoders) across five independent human single-cell cohorts totaling 225,517 cells and 63 evaluation units, spanning CRISPRi iPSCs (KOLF2.1J), pancreatic cancer cells (GSE292402), paired pre/post-chemotherapy ovarian cancer (GSE165897), paired pre/post anti-PD-1 colorectal cancer (GSE205506), and healthy organs (Tabula Sapiens). Official Stage-2 ExpressionDecoders substantially improved CellGemma over Stage-1 residual tokens (+0.0422 Spearman r, +53.51 percentage points Top-100 direction accuracy, FDR < 0.001), yet two-stage CellGemma still trailed in-domain Population Mean-Shift (-0.1435), Geneformer (-0.1435), and LightGBM (-0.0595, all FDR < 0.0001), and inverted correlation on anti-PD-1 colorectal tumors (-0.0422). Internal audits revealed low stochastic self-consistency (mean Jaccard = 0.1121), invariant residual norms on ineffective perturbations (L2 = 2.0088 versus 2.0196 on clean perturbations), Stage-1 collapse upon gene-label permutation (-0.0310, FDR < 0.0001), and 75.00% to 84.18% Top-50 overlap with vital-organ high-expression genes. A zero-leakage three-tier post-hoc calibration pipeline lowered prediction error (-0.0005 MSE, FDR < 0.0001), shrank null hallucination by 81.5% (L2 = 0.3722), and reduced Top-50 vital-organ overlap by 76.65 percentage points (FDR < 0.0001).

---

## 9. A genome-scale cis-regulatory atlas of human endoderm development

bioRxiv · 预印本 · 2026-12-09 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：大规模 CRISPRi Perturb-seq 构建人类内胚层 cis 调控元件-基因链接图谱，并训练 egNexus 预测模型（在 distal 互作上超越 AlphaGenome），直接命中我的增强子功能预测、调控基因组学与单细胞扰动兴趣。
- **任务与验证范围**：输入：>10,000 个候选 CRE 的 CRISPRi Perturb-seq 扰动数据 + 单细胞多组学 + 44 株遗传多样化 PSC 的自然变异；输出：顺式元件-靶基因（cis-E2G）链接及 CRE 扰动到下游发育程序的传导。体系：人类多能干细胞定向内胚层分化（发育动态过程，区别于稳态细胞系）。验证范围：eQTL 独立遗传学支持；与 ENCODE K562 CRISPR 基准及 scE2G、AlphaGenome 对比；egNexus 能否泛化到内胚层以外的细胞类型，摘要未说明。
- **核心方法**：以迄今最大规模人类发育系统 CRE CRISPRi Perturb-seq 筛选为训练数据训练预测模型 egNexus（预测 cis-E2G 链接），并配套 CRISProg 将 CRE 扰动经靶基因关联到下游发育程序。
- **主要发现与证据**：扰动 >10,000 个候选 CRE 鉴定出 1,770 条 cis-E2G 链接（ENCODE K562 聚合基准仅 471 条），44 株 PSC 的 eQTL 提供独立支持；egNexus 预测 >20,000 条链接，尤其在远端交互上优于 scE2G 和 AlphaGenome，核心结论是上下文匹配（尤其扰动）训练数据的重要性。
- **可借鉴点（研究建议）**：推测：对我的增强子活性预测，用与目标细胞类型匹配的扰动数据（CRISPRi/CRISPRa）作监督信号微调预训练模型，可能优于依赖稳态细胞系代理标签或基础模型零样本预测——这是基于该文'上下文匹配训练数据'结论向我的任务的推断，论文本身未在增强子活性预测任务上验证此点。
- **迁移边界**：原论文任务是内胚层体系中的 cis-E2G 链接预测（元件→靶基因配对），与我的 DNA 序列→增强子活性回归及预训练模型 padding 研究是不同任务；其'上下文匹配数据优于通用基础模型'仅在 E2G 链接任务和内胚层分化体系内得到证明，不能当作预训练模型 padding 处理或跨细胞类型增强子活性预测的已证明结论；AlphaGenome 在远端交互上的失利是任务特定观察，而非基础模型序列建模能力的普适判据。
- **阅读时核实**：egNexus 的输入表示如何设计——序列窗口长度、是否纳入细胞类型特异性多组学特征、远端距离如何编码——其对 AlphaGenome 的远端优势究竟来自纯序列建模、上下文特征还是更长的输入窗口；这直接决定该结论能否迁移到序列输入长度与 padding 敏感性分析。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.07.772082v1) · [DOI](https://doi.org/10.64898/2026.12.07.772082)

作者：Luo, R., Turhan, B., Yang, Y. et al. (17 authors)
来源标注的末位/通讯作者：Danwei Huangfu
机构：Memorial Sloan-Kettering Cancer Center

### 英文摘要

Reconstructing gene regulatory networks during human development requires identifying functional cis-regulatory elements (CREs) and their target genes, yet current large-scale regulatory maps derive largely from steady-state cell lines and miss dynamic interactions that emerge during developmental transitions. Here, we establish a cis-regulatory atlas of human definitive endoderm differentiation by integrating the largest CRE CRISPRi Perturb-seq screen to date in a human developmental system with single-cell multiomics, natural genetic variation, and predictive modeling. Perturbation of more than 10,000 candidate CREs identified 1,770 cis-element-to-gene (cis-E2G) links, compared with 471 in the current ENCODE CRISPR benchmark aggregated from multiple studies in a cancer cell line (K562). Expression quantitative trait locus mapping in a village of 44 genetically diverse human pluripotent stem cell lines provided independent genetic support for these links. We developed egNexus, trained on these perturbation data, which predicted more than 20,000 cis-E2G links and outperformed scE2G and AlphaGenome, particularly for distal interactions, highlighting the importance of context-matched training data, particularly perturbation data. Finally, we developed CRISProg to link CRE perturbations through their target genes to downstream developmental programs. This study provides a foundation for reconstructing developmental regulatory networks, interpreting noncoding variation, and training AI models of gene regulation.

---

## 10. Heimdall: Disentangling tokenizer design in single-cell foundation models.

Cell genomics · 期刊文献 · 2026-12-11 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：Heimdall 系统解构单细胞基础模型的 tokenizer 设计对跨组织/跨物种泛化的影响，与我'评估 padding 策略对预训练基因组基础模型影响'的项目在方法论上高度平行。
- **任务与验证范围**：输入：scRNA-seq 数据及可分解为模块的多种 tokenization 方案（基因身份、表达值编码、基因排序等设计轴）；输出：各设计轴对模型泛化（跨组织、跨物种、跨基因 panel）及反向扰动预测影响的系统评估。物种：涉及跨物种评估但具体物种摘要未说明；体系：单细胞 RNA-seq。验证范围：明确覆盖跨组织、跨物种、跨基因 panel 泛化，即跨细胞/组织类型迁移是核心考察点。
- **核心方法**：将 tokenization 分解为模块化设计轴，用最小化 transformer 骨干在受控条件下系统消融，量化各设计轴对泛化的贡献——本质是输入表示的受控消融/元评估框架。
- **主要发现与证据**：不存在全局最优 tokenizer；稳健迁移依赖少数设计轴（基因身份、表达编码、排序），且其重要性随任务和训练 regime 变化，说明 tokenization 是与泛化交互的组件。摘要未给出具体性能数字或基线对比。
- **可借鉴点（研究建议）**：其“分解设计轴 + 最小骨干受控消融”的评估范式可迁移到 DNA 序列预训练模型的 padding/输入表示研究——这是我的推测：padding 影响可能同样依赖任务与训练设置，应分轴评估而非寻找全局最优方案。
- **迁移边界**：原论文对象是 scRNA-seq 的基因表达 tokenization（token 语义为基因+表达值），与 DNA 核酸序列的 tokenization/padding 任务本质不同；其“设计轴重要性随任务变化”的结论不能直接推出增强子活性预测中 padding 的作用方式，跨组织/跨物种泛化证据也不构成跨细胞类型增强子预测泛化的证明。可迁移的是评估方法论，而非具体结论。
- **阅读时核实**："ordering" 设计轴的具体实现是什么（是否涉及位置编码或序列长度/填充策略），其影响是否随基因数/序列长度变化——这直接关系到 padding 与位置信息交互这一我关心的机制，需在原文核实。

[原文](https://pubmed.ncbi.nlm.nih.gov/43172223/) · [DOI](https://doi.org/10.1016/j.xgen.2026.101458)

作者：Ellie Haber, Shahul Alam, Nicholas Ho et al. (9 authors)
来源标注的末位/通讯作者：Jian Ma
机构：Ray and Stephanie Lane Computational Biology Department, Kenneth C. Griffin School of Computer Science, Carnegie Mellon University, Pittsburgh, PA, 15213, USA. Electronic address:

### 英文摘要

Foundation models for single-cell RNA sequencing (scRNA-seq) are increasingly being used, yet their performance depends on how cells are tokenized. Single-cell data lack a canonical tokenization scheme, leaving choices in single-cell foundation models (scFMs) heuristic and difficult to evaluate. We introduce Heimdall, a unified framework for dissecting and redesigning scFM tokenizers. By decomposing tokenization into modules, Heimdall identifies components contributing to robust generalization and enables principled tokenizer design. Using a minimal transformer backbone, we find that tokenizer design affects cross-tissue, cross-species, and cross-gene-panel generalization and reverse perturbation prediction. Rather than identifying a globally optimal tokenizer, Heimdall reveals that robust transfer depends on a small set of design axes, especially gene identity, expression encoding, and ordering, that expose different biological priors to the model. Their importance varies across tasks and training regimes, highlighting tokenization as an interacting component of scFM generalization. These findings provide design principles and reusable infrastructure for more robust scFMs.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：合并补扫至 12 月 12 日，PubMed、bioRxiv 从 12 月 6 日起，arXiv 从 12 月 2 日起。共抓取 605 篇，跨源及历史去重后 492 篇，粗筛后评分 136 篇，推荐 10 篇。
