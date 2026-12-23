# Paper Scout 日报 2026-12-23

共推荐 **4** 篇论文。

## 1. CLAMP predicts knockdown responses across cell types from gene attributes and prior measurements

arXiv · 预印本 · 2026-12-20 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接命中我关注的单细胞扰动预测与virtual cell方向，实现跨未见基因和细胞类型的零样本knockdown响应预测。
- **任务与验证范围**：输入：分子先验（基因属性/序列特征）+ 受体细胞基线转录组 + 少量已有跨细胞测量；输出：零样本预测基因敲低后的转录响应，并随实验测量累积做渐进校准。物种与具体细胞体系摘要未说明；验证覆盖 3,627 个匹配的靶基因-细胞对及七项外部研究的 39,697 个候选，含留出基因家族与跨细胞类型评估。
- **核心方法**：CLAMP：将分子先验与基线转录组融合的多模态机器学习框架，支持零样本预测与基于累积测量的渐进校准（具体模型架构摘要未说明）。
- **主要发现与证据**：静息共表达不足以判定干预方向；跨留出基因家族学习使稀疏响应的零样本恢复率较线性模型近乎翻倍；在 3,627 个靶-细胞对上，仅三次跨细胞测量即弥合序列-only 与全输入之间 69% 的精度差距，使序列-only 预测超越未参照的八源先验；在七项外部研究 39,697 个候选上 top-decile 符号精度富集 2.7 倍；直接预测还分离出基础模型遗漏的靶标特异信号并提升组合精度。
- **可借鉴点（研究建议）**：推测性借鉴：其「少量细胞类型特异测量即可大幅弥合序列-only 与全输入精度差距」的渐进校准思路，或可启发我在用虚拟表观遗传特征预测新细胞类型增强子活性时，以少量真实测量（如 ChIP/ATAC）对预测做校准；此为对本人研究的推测建议，论文未在增强子任务上验证该策略。
- **迁移边界**：原论文任务是敲低扰动响应预测，输入依赖基线转录组与先验测量，与我从 DNA 序列预测增强子活性的任务不同；其跨细胞类型零样本泛化仅在扰动响应语境下证明，不能视为对增强子活性跨细胞泛化的已证结论；论文完全不涉及预训练基因组学模型的 padding 问题，相关结论不可迁移。
- **阅读时核实**：需核实：sequence-only 输入的确切构成（靶基因 DNA 序列还是序列衍生属性），以及三次跨细胞测量闭合 69% 精度差距的校准机制（测量以何种形式注入模型、最少测量数与细胞类型选择是否有约束），以判断该校准策略能否移植到增强子活性预测。

[原文](https://arxiv.org/abs/2612.32901)

作者：Cheng Zuo, Shuming Wang, Xiaojun Qian et al. (11 authors)
机构：当前 API 未提供机构信息

### 英文摘要

Predicting cellular responses to genetic perturbations across unseen genes and cell types remains a central challenge in building virtual cells. Here we introduce CLAMP, a multimodal framework integrating molecular priors with recipient basal transcriptomes to enable zero-shot prediction of knockdown responses and progressive calibration as experimental measurements accumulate. We show that resting co-expression is insufficient to resolve intervention direction, whereas learning across held-out gene families nearly doubled zero-shot recovery of sparse responses over linear models while covering poorly annotated targets. Across 3,627 matched target-cell pairs, three cross-cell measurements closed 69% of the precision gap between sequence-only and full inputs, allowing sequence-only predictions to surpass unreferenced eight-source priors. Direct predictions further isolated target-specific signals missed by foundation models and improved combined precision. Across 39,697 candidates from seven external studies, CLAMP enriched top-decile signed precision 2.7-fold, linking biological priors with accumulating measurements to guide perturbation modeling and experimental design.

---

## 2. Teaching Large Language Models Spatial Intercellular Regulatory Relationships

arXiv · 预印本 · 2026-12-20 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：用LLM后训练学习细胞间空间调控关系并零样本泛化到未见细胞类型、基因和器官，与我的跨细胞类型泛化、调控基因组学和基础模型兴趣高度契合。
- **任务与验证范围**：输入：以句子集合编码的目标细胞空间微环境（邻近细胞的基因表达谱、空间位置、细胞类型）→ 输出：目标基因相对其细胞类型特异表达基线的上调/下调二分类预测；体系：人类成像式空间转录组（1150万细胞、412张组织切片、3种成像技术）；验证：留出数据集零样本评估，覆盖未见器官、基因与细胞类型，跨全部三种成像技术（跨细胞类型泛化为摘要明确主张）
- **核心方法**：对通用大语言模型做空间后训练（post-training）：以898.7M问答对加423.8M成对比较的指令/偏好式训练，将细胞微环境序列化为自然语言句子
- **主要发现与证据**：CS2在未见器官、基因、细胞类型上零样本预测微环境关联的基因表达变化且无需微调；证据为跨三种成像技术留出数据集的零样本评估，但摘要未给出具体性能数字或对照基线
- **可借鉴点（研究建议）**：可推测借鉴其「相对细胞类型基线的增量预测」范式（预测变化量而非绝对活性）与大规模QA+成对比较的后训练配方，用于跨细胞类型增强子活性预测或预训练基因组学模型的下游适配——此为我的推测，论文未在序列任务上验证
- **迁移边界**：原任务是人类组织空间转录组的细胞间调控关系预测，与我的DNA序列→增强子功能任务在数据模态与调控层级（细胞间信号 vs 顺式元件）上均不同；其跨细胞类型/组织零样本泛化仅在其空间任务上证明，不能当作序列模型跨细胞类型泛化的证据；摘要亦未涉及序列tokenization或padding问题
- **阅读时核实**：零样本泛化结论的证据强度：评估采用了哪些基线（如非空间模型或细胞类型均值预测器）与量化指标？摘要未给出数字，需核实泛化优势是否相对合理基线成立

[原文](https://arxiv.org/abs/2612.33516)

作者：Xiao Xiao, Shiyang Zhang, Sizhuang He, Jiashu He, Marissa Mao
机构：当前 API 未提供机构信息

### 英文摘要

Cells within multicellular tissues reside in spatially organized microenvironments, where intercellular interactions shape gene expression and cellular functions. Deciphering cell state-niche relationships is therefore fundamental to understanding the regulatory networks governing tissue development, homeostasis, and disease. However, existing methods typically require dataset-specific training and are architecturally constrained in their ability to generalize to unseen cell types and genes, leaving the transferability of these relationships across gene panels, cell types, and tissues largely unexplored. Here, we introduce CS2 (Cell Sentence Spatial), a spatially post-trained large language model for learning and predicting intercellular regulatory relationships. CS2 represents a cell's niche as a collection of sentences, each encoding a neighboring cell's gene expression profile, spatial location, and cell type, and predicts whether a target gene is up- or downregulated relative to its cell-type-specific expression baseline. We assembled human imaging-based spatial transcriptomics datasets comprising 11.5 million cells across 412 tissue sections and three imaging technologies. Post-training combined 898.7 million direct question--answer pairs with 423.8 million pairwise comparisons and processed $7.6 \times 10^{10}$ tokens. Through zero-shot evaluation on held-out datasets spanning unseen organs, genes, and cell types across all three imaging technologies, we demonstrate that CS2 predicts niche-associated gene expression changes without fine-tuning. Together, CS2 establishes a generalizable framework for learning spatial intercellular regulatory relationships using LLMs and demonstrates the transferability of cell state-niche relationships across diverse human tissues and spatial transcriptomics datasets.

---

## 3. VCDesign: Finite-Budget Intervention Design for Virtual Cells

arXiv · 预印本 · 2026-12-20 · 相关性 7/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：直接针对 virtual cell 模型的扰动干预设计，命中我关注的 virtual cell 与 single-cell perturbation 方向，且讨论如何用学习到的效应映射在有限实验预算下选择干预。
- **任务与验证范围**：输入：期望细胞状态（含Hallmark程序、疾病签名等目标）、可测试的候选干预库、历史扰动响应数据（Perturb-seq）与有限实验预算；输出：预算约束下的候选干预排序。物种摘要未明示（STRING/Hallmark提示人类体系）；体系为CRISPRi Perturb-seq；验证覆盖三个held-out细胞系，且所选候选自身响应从未用于效应学习；效应转移为基因间转移，训练/评估细胞系的具体划分摘要未详述。
- **核心方法**：将干预设计形式化为预算约束下的候选排序问题，把检索、识别、正向模拟与直接评分统一到归一化效用尺度；核心是通过学习映射（VCDesign-CED）或STRING蛋白网络邻居平均，将已测基因的扰动效应转移到未测候选上。
- **主要发现与证据**：三个held-out细胞系的CRISPRi Perturb-seq实验验证：预算为20时归一化效用从直接评分的0.440升至VCDesign-CED的0.499、STRING邻居平均的0.530；遮蔽候选的功能邻域使单基因目标增益约减半，表明功能相关基因的实测响应是增益主要来源；响应预测精度不能可靠反映决策质量——拟合held-out响应更好或相当的模型可能排序更差。
- **可借鉴点（研究建议）**：对我研究的推测性启发：评估序列-to-功能模型时，回归精度未必等同于下游决策效用，可考虑设计更贴近实际使用场景的效用型评估（如预算约束下候选增强子的排序质量）而非仅看预测精度；此为跨任务推测，论文未在增强子或序列模型上验证。
- **迁移边界**：原论文任务为转录组层面的扰动干预设计，输入是基因/扰动而非DNA序列，与我的序列→增强子活性任务在输入表示与输出粒度上均不同；其效用评估思想与'精度≠决策质量'结论仅可作概念参考，具体数字不可外推；论文的跨细胞系效应转移与我的跨细胞类型增强子泛化是不同问题；padding问题论文完全未涉及。
- **阅读时核实**：归一化效用（0=随机排序、1=最优排序）的具体定义与计算方式，以及'响应预测精度不能可靠指示决策质量'的实验证据细节（对比了哪些模型、精度与排序质量的背离程度如何）——这决定该评估思想能否严谨迁移到我的增强子预测评估。

[原文](https://arxiv.org/abs/2612.33392)

作者：Bo Li, Lin Wang, Bob Zhang et al. (10 authors)
机构：当前 API 未提供机构信息

### 英文摘要

Virtual-cell models aim to predict how cells respond to perturbations, but experimental planning asks a different question: given a desired cell state, the interventions a laboratory can test and a budget for only a few of them, which should be tested? Current methods are usually judged by response-prediction accuracy or by recovery of a known perturbation, and neither scores the experiments a researcher would run. We introduce VCDesign, which casts intervention design as ranking a library of candidates under a budget and evaluates the selected candidates by their transcriptomic responses measured in held-out replicates, placing retrieval, identification, forward simulation and direct scoring on one scale. In CRISPRi Perturb-seq screens of three held-out cell lines, historical perturbation responses improve the selection of candidates whose own responses were never available for effect learning. At a budget of 20 selections, normalized utility (0 for random ranking, 1 for the best ordering) rises from 0.440 with direct scoring to 0.499 when effects are transferred from other genes' responses by a learned map (VCDesign-CED), and to 0.530 by a simple average over neighbours in the STRING protein network. Transfer also improves selection for Hallmark programme and disease-signature targets. Measured responses of functionally related genes are a major source of the gain: masking each candidate's functional neighbourhood roughly halves it on single-gene targets. Response-prediction accuracy does not reliably indicate decision quality: models that fit held-out responses better or equally well can rank candidates worse. These findings show that intervention-design capability depends on the functional coverage of measured perturbations and must be assessed by the utility of the interventions selected.

---

## 4. Interpretable classifiers teach a small language model to predict context-dependent perturbation response

arXiv · 预印本 · 2026-12-20 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：用可解释分类器作为特权信息对小语言模型做后训练以预测上下文依赖的扰动响应，与我关注的扰动预测和生物表示学习高度相关。
- **任务与验证范围**：输入：癌症细胞系/类器官的基线转录组 + 扰动信息（问答形式）；输出：特定背景下对扰动的响应/敏感性预测。体系：1,385个癌症细胞系与类器官、111种扰动、26,624条问答（物种摘要未明确说明）。验证：报告了对未见扰动的泛化评估（性能仍有限）；是否按细胞系留出做跨细胞系验证，摘要未说明。
- **核心方法**：用正则化回归等可解释分类器提取预测基因并生成机制报告作为特权信息，充当教师对小规模语言模型（4B参数）进行后训练（含强化学习），并以'引用基因的相对准确率'作为RL奖励量化模型恢复的可解释预测信号。
- **主要发现与证据**：4B模型后训练后balanced accuracy从51%升至67%、相对准确率从60%升至86%，接近逐扰动专用分类器并优于更大规模商用模型；引用的基因被验证具有预测性，但对未见扰动的泛化仍有限，scaling趋势提示改进空间。
- **可借鉴点（研究建议）**：可借鉴'可解释模型作教师+特征归因作为RL奖励'的蒸馏范式，探索将增强子先验知识（如已知motif/TF证据）注入预训练基因组学模型的后训练——这是针对我研究的推测性建议，论文本身未在DNA序列任务上验证该范式。
- **迁移边界**：原论文处理的是基因表达表格数据上的扰动响应预测，与我的DNA序列→增强子活性任务在输入模态与输出对象上均不同；其自身跨扰动泛化已显有限，故跨任务迁移（尤其跨细胞类型增强子活性）不应视为已证明；'引用基因'奖励机制在序列motif层面的对应物未经检验；与padding对预训练基因组学模型的影响无直接关联。
- **阅读时核实**：训练/测试划分是否在细胞系层面留出（而非仅按扰动划分）？51%→67%的提升是在未见过的细胞系上还是在训练分布内细胞系上取得——这直接决定其跨上下文泛化结论的强度，也关系到该范式能否类比到我的跨细胞类型增强子任务。

[原文](https://arxiv.org/abs/2612.33432)

作者：Barbara Bodinier, Gaetan Dissez, Lucile Ter-Minassian, Denis Fouchard, Nitesh Kamlashankar Pandey, Roberta Codato, Almudena Espin-Perez
机构：当前 API 未提供机构信息

### 英文摘要

Predicting from baseline transcriptomics which cancer models are sensitive to a perturbation underpins drug discovery. Perturbation-specific classifiers require screening data per perturbation and provide no biological rationale. Large language models (LLMs) perform at chance, preventing their direct use as teachers for post-training. Here, we curate a question-answer benchmark of 26,624 context-dependent responses, spanning 111 perturbations across 1,385 cancer cell lines and organoids, and combine machine learning with LLM post-training. Mechanism reports with predictive genes from regularized regressions serve as privileged information for the teacher. We introduce relative accuracy with cited genes, quantifying the predictive signal recovered and rewarding it during reinforcement learning. Post-training a 4-billion-parameter model raises balanced accuracy from 51% to 67% and relative accuracy from 60% to 86%, approaching perturbation-specific classifiers and outperforming larger commercial models. While accuracy on unseen perturbations remains modest, cited genes are predictive and scaling trends suggest potential for better generalisation.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-20 00:00, 2026-12-23 00:00) UTC；抓取 arxiv 29/biorxiv 121/pubmed 54 → 粗筛 30 篇 → LLM 选中 4 篇；arXiv 独立窗口 [2026-12-20 00:00, 2026-12-23 00:00) UTC
