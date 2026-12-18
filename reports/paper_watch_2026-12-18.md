# Paper Scout 日报 2026-12-18

共推荐 **6** 篇论文。

## 1. K-Nexus predicts perturbation-responsive single-cell expression distributions through gene-to-cell AI modeling

bioRxiv · 预印本 · 2026-12-17 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：预测未见遗传扰动后的单细胞转录分布并强调跨细胞环境泛化，直接命中我在 single-cell perturbation 与 virtual cell 上的兴趣。
- **任务与验证范围**：输入：遗传扰动信息 + 调控/功能先验知识（图编码）+ 单细胞表达数据（含仅对照细胞的情形）；输出：扰动后单细胞转录组分布及差异表达基因。物种摘要未明确说明（涉及黑素瘤-T细胞共培养等体外体系）。验证范围：六个单细胞扰动数据集、八个对比方法；明确做了跨细胞类型验证——在未见细胞系上仅用对照细胞适配，再用 5% 扰动微调；另有回顾性共培养筛选与前瞻验证（CCT3）。
- **核心方法**：层级式 gene-to-cell 框架：图编码先验知识 + 多头注意力聚合受扰动调控的基因表征 + 响应加权的分布预测损失（预测表达分布而非点估计）。
- **主要发现与证据**：在六个数据集上相对八个基线提升差异表达基因及其表达分布的恢复，分布指标增益集中于扰动响应基因；在未见细胞系上仅用对照细胞适配即优于对比方法，5% 扰动微调进一步提升；回顾性筛选富集免疫逃逸扰动并恢复已验证调控子 CD58、STAT1、JAK1，提名 CCT3 待前瞻验证。
- **可借鉴点（研究建议）**：（推测性借鉴，非论文已证明）其'仅用对照细胞适配到未见细胞系'的跨上下文迁移策略与响应加权损失（对稀疏响应信号加权），或可类比到缺乏目标细胞类型标注时的跨细胞类型增强子活性预测，但论文未在序列-增强子任务上验证此点。
- **迁移边界**：原任务为基因级扰动→单细胞表达分布预测（基因表征 + 图先验 + 分布损失），与我的 DNA 序列→增强子活性（sequence-to-function）在输入模态与输出对象上均不同；其跨细胞上下文泛化仅在扰动响应任务上得到证明，不能等同于增强子活性的跨细胞类型泛化；摘要完全不涉及预训练基因组学模型或 padding 问题，任何方法迁移需自行实验验证。
- **阅读时核实**：未见细胞系上'仅用对照细胞适配'的具体机制：适配时更新哪些模块参数、是否要求基因集与扰动库对齐、与零样本直接推理的量化对比如何——这决定该跨上下文策略能否迁移到无标注细胞类型的增强子预测。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.15.774442v1) · [DOI](https://doi.org/10.64898/2026.12.15.774442)

作者：Zhao, Z., Li, B., Sano, A., Kalluri, R.
来源标注的末位/通讯作者：Raghu Kalluri
机构：University of Texas Medical Branch

### 英文摘要

Predicting transcriptional responses to unseen genetic perturbations could reduce experimental screening, but generalization across perturbations and cellular contexts remains challenging because sparse response signals are obscured by non-responsive genes and single-cell measurements are heterogeneous and unpaired. Here we introduce K-Nexus, a hierarchical gene-to-cell framework for predicting post-perturbation transcriptomic distributions. K-Nexus integrates regulatory and functional knowledge through graph-based encoding, aggregates expression-modulated gene representations using multi-head attention, and applies a response-weighted distributional objective to emphasize perturbation-induced changes. Across six single-cell perturbation datasets, K-Nexus improved recovery of differentially expressed genes and their expression distributions relative to eight comparators, with the most consistent gains in distributional metrics focused on perturbation-responsive genes. In a previously unseen cell line, K-Nexus outperformed competing methods after adaptation using control cells alone, without target-cell-line perturbation responses, and improved further after fine-tuning on only 5% of available perturbations. In a retrospective melanoma-T-cell co-culture screen, K-Nexus-derived features enriched experimentally supported immune-evasion perturbations, recovered the validated regulators CD58, STAT1 and JAK1, and nominated CCT3 for prospective validation. These results establish response-aware distributional learning as an effective approach for predicting single-cell perturbation responses across cellular contexts and prioritizing candidates for experimental investigation.

---

## 2. PertVC: biologically informed prediction of single-cell transcriptional responses to genetic perturbations

bioRxiv · 预印本 · 2026-12-17 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：面向virtual cell建模的扰动响应预测，并系统分析模型泛化的决定因素，契合我的 single-cell perturbation 与 virtual cell 研究兴趣。
- **任务与验证范围**：输入：遗传扰动（单基因或组合扰动）及细胞情境信息；输出：扰动后的单细胞转录响应/差异表达基因（DEG）预测。物种与具体细胞体系摘要未说明（仅称多个公共基准）。验证范围：在多个公共基准上评估单基因与组合扰动预测，聚焦对未见扰动和细胞情境的泛化；是否跨细胞类型验证摘要未明确说明。
- **核心方法**：生物学先验引导的虚拟细胞建模框架：多源先验信息编码扰动表征，结合 DEG 感知的学习目标（深度学习范式），并配套系统性评估指标选择与泛化影响因素分析。
- **主要发现与证据**：在多个公共基准上，PertVC 于单基因与组合扰动预测达到 SOTA，整体评估优于现有深度学习方法与线性基线；对功能相关基因的扰动可捕捉生物学一致的转录响应；泛化分析强调扰动覆盖度是影响模型泛化的关键因素（摘要未给出具体性能数值）。
- **可借鉴点（研究建议）**：（推测性建议，非论文已证明）其“泛化影响因素分析 + 判别性评估指标体系”的评估框架，或可迁移到我的增强子活性预测研究中，用于量化训练细胞类型覆盖度对跨细胞类型泛化的影响，并避免整体指标被非差异区域稀释。
- **迁移边界**：原论文任务是以基因为中心的扰动→转录响应预测，我的任务是 DNA 序列→增强子活性（顺式调控层面），二者输入输出与建模对象均不同；其“扰动覆盖度决定泛化”的结论仅在扰动响应任务上验证，不能直接当作增强子模型跨细胞类型泛化或 padding 影响的已证明结论；先验引导编码与我的虚拟表观遗传特征仅有思路上的类比性。
- **阅读时核实**：待核实：“扰动覆盖度”这一泛化关键因素具体如何量化与验证（是否通过控制训练扰动集合的消融实验）？其泛化分析是否将“未见扰动”与“未见细胞情境”两种泛化分开评估？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.16.774720v1) · [DOI](https://doi.org/10.64898/2026.12.16.774720)

作者：Liu, G., Wang, T., He, H. et al. (19 authors)
来源标注的末位/通讯作者：Xin Li
机构：Institute of Zoology, Chinese Academy of Sciences

### 英文摘要

Accurate in silico prediction of cellular transcriptional responses to genetic perturbations is critical for deciphering gene regulation and advancing therapeutic discovery. However, a fundamental challenge in virtual cell modeling is the limited generalization across unseen perturbations and cellular contexts, particularly in accurately predicting perturbation-induced differentially expressed genes (DEGs). Here, we introduce PertVC, a biologically informed framework that integrates multi-source prior-guided perturbation encoding and DEG-aware learning to improve the accuracy and generalizability of perturbation response prediction. We further systematically select discriminative evaluation metrics and investigate the factors underlying model generalization, highlighting the importance of perturbation coverage. Across multiple public benchmarks, PertVC achieves state-of-the-art performance in single-gene and combinatorial perturbation prediction, outperforming existing deep learning methods and linear baselines in overall evaluations. Furthermore, PertVC captures biologically coherent transcriptional responses to perturbations of functionally related genes. Together, PertVC provides a biologically grounded framework for accurate perturbation prediction, multidimensional evaluation, and generalization analysis.

---

## 3. Cells are not sentences: rank-based tokenization in single-cell foundation models limits the capture of gene regulation

bioRxiv · 预印本 · 2026-12-17 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统论证rank-based tokenization使单细胞基础模型学到共现而非共变关系、无法捕获基因调控，与我评估输入编码策略如何影响预训练模型的课题在方法论上直接呼应。
- **任务与验证范围**：输入：单细胞基因表达数据（细胞被编码为按表达排名排序的基因 token 序列）；输出：基因/细胞表示，用于 GRN 推断、扰动响应预测、细胞类型分类等下游评估。物种摘要未说明；涉及真实单细胞数据（含 T 细胞状态、ChIP-seq 交互、CRISPRi 效应）。验证范围：模拟 GRN + 真实数据（T 细胞跨状态比较）；更大范围的跨细胞类型验证摘要未说明。
- **核心方法**：对预训练 rank-tokenized transformer 表示的机制性剖析：区分共现（跨细胞共享排名上下文）与协变（表达水平协同变化）两类基因关系，并以统计基线（atlas 级 PCA、共现统计、均值基线）为对照，检验模型表示是否超越统计关联。
- **主要发现与证据**：rank tokenization 训练使基因几何对齐共现而非协变；GRN 恢复接近随机水平，表达感知方法恢复更高；ChIP-seq 交互恢复仅与 atlas 级 PCA 相当；扰动响应预测不超过简单均值基线，而外部基因知识带来更大增益。结论：排序 token 化强化共现但不捕获调控性协变，表达编码与训练目标是联合改进方向。
- **可借鉴点（研究建议）**：该论文'输入编码选择决定预训练模型捕获哪类生物关系'的分析范式可借鉴到我的 padding 研究：可类似检验 padding 是否改变模型捕获的序列特征关联，而非只看端到端指标——这是我的推测，论文本身未涉及 padding 或序列模型。
- **迁移边界**：原论文任务为单细胞表达建模（细胞=基因 token 序列，token 顺序由人为排名决定），与我的 DNA 序列→增强子功能任务不同模态；其'rank 排序损害协变捕获'的结论不能直接迁移到 token 顺序具有生物学意义的 DNA 序列模型，跨任务泛化未证明。可迁移的仅是'编码伪影 vs 统计基线'的评估方法论。
- **阅读时核实**：摘要未列出具体评估的 scFM（如 Geneformer/scGPT）及'表达感知方法'的具体编码实现；需核实 rank tokenization 的局限是普遍性问题还是特定模型/基准选择所致，以及表达编码与训练目标两个因素是否被解耦验证。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.16.774671v1) · [DOI](https://doi.org/10.64898/2026.12.16.774671)

作者：Xue, Z., Gao, Y., Jia, Y., Casale, F. P., Theis, F. J., Wang, W., Kotlarz, D.
来源标注的末位/通讯作者：Daniel Kotlarz
机构：Institute of Translational Genomics, Helmholtz Zentrum Muenchen - German Research Center for Environmental Health, Neuherberg, Germany; Department of Pediatrics

### 英文摘要

Single-cell foundation models (scFMs) learn representations of gene expression by treating cells as sequences of gene tokens, often ordered by expression rank. These models perform competitively in benchmarks of cell-type classification, yet they often provide limited improvements over simpler methods for regulatory network inference and perturbation prediction. Here we investigate whether these limitations relate to the gene relationships learned during pretraining. Specifically, we distinguish co-occurrence, reflecting shared rank contexts across cells, from co-variation, reflecting coordinated changes in expression levels. Two genes can occupy distant positions in expression-ranked sequences yet co-vary as a result of regulatory interactions. We thus test which relationships rank-based models learn and whether these model representations provide regulatory information beyond these statistical associations. During training, rank-tokenized transformers aligned their gene geometry with rank co-occurrence rather than co-variation, whereas expression-based approaches aligned substantially better. In GRN inference evaluation, rank-tokenized models recovered the simulated GRN at near-chance levels, while expression-aware approaches achieved higher recovery. In real single-cell data, pretrained embeddings recovered ChIP-seq interactions comparably to atlas-scale PCA and co-occurrence. Across T-cell states, changes in model-derived gene similarities showed little correspondence with changes in CRISPRi effects. Their representations also did not improve over a simple mean baseline in perturbation-response prediction, compared to substantially larger gains from external gene knowledge. Thus, capturing ranking-derived associations did not translate into substantial additional performance for regulatory prediction. These findings show that rank-tokenized training can reinforce gene co-occurrence without capturing co-variation caused by gene regulation. We identify expression encoding and training objectives as joint priorities for improving scFMs for regulatory inference and perturbation prediction. Our study exposes a limitation of adapting language-model formulations to single-cell data. Progress towards mechanistic cell modeling should therefore be assessed by whether alternative encoding approaches capture state-dependent gene regulatory effects, beyond their performance in cell-level classification and transfer.

---

## 4. A virtual-cell engine for dissecting dynamic gene regulatory network and in silico perturbation.

Cell reports methods · 期刊文献 · 2026-12-16 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：自称virtual-cell引擎，用Transformer重建时间分辨GRN并支持in silico扰动，同时命中我的 virtual cell 与 single-cell perturbation 兴趣。
- **任务与验证范围**：输入：伪时间排序的单细胞转录组数据（观察窗内的表达矩阵）→ 输出：有向TF-靶基因调控系数（时间分辨的动态GRN）、预测窗表达、以及in silico扰动后的细胞命运预测。物种/体系：小鼠胚胎干细胞分化、造血分化，及7个BEELINE分化基准数据集。验证范围：跨11个竞争方法、4项指标的基准评测，覆盖多个分化数据集；但单一模型是否跨细胞类型迁移训练/泛化，摘要未说明。
- **核心方法**：将动态GRN重建表述为逆预测问题：用带时间掩码与TF源掩码的Transformer，从伪时间排序细胞的观察窗表达预测预测窗表达，并从中提取有向TF-靶基因系数，进而做虚拟扰动分析。
- **主要发现与证据**：在7个BEELINE分化数据集上，4项评估指标的平均表现居11个竞争方法之首；小鼠ESC分化中识别已知及候选调控因子，预测的Nanog靶点获多模态表观基因组证据支持；造血分化中重建动态调控轨迹并预测Gata1、Spi1扰动后的细胞命运变化。
- **可借鉴点（研究建议）**：可借鉴其'逆预测+结构化掩码'建模范式与in silico扰动的验证思路——例如对我的序列→增强子活性模型做虚拟扰动（motif突变/删除）以检验模型是否学到因果性调控语法；这是针对我研究的推测性建议，论文本身未在DNA序列层面验证此类做法。
- **迁移边界**：原论文输入是基因×细胞的表达矩阵，我的任务是DNA序列→增强子活性，数据模态与目标均不同；其掩码针对时间结构与TF来源方向性，与预训练基因组学模型的padding/序列掩码问题不同源，不能直接类比；其'虚拟细胞'与我'虚拟表观遗传特征'仅概念相似、机制不同；BEELINE上的领先表现不构成对序列任务或跨细胞类型泛化的证据。
- **阅读时核实**：需核实其时间掩码与TF源掩码的具体构造方式（如何编码基因身份、如何保证系数的方向性/可辨识性），以及BEELINE评测是否为每个数据集单独训练——若是，则'最高平均性能'反映的是逐数据集拟合能力而非跨细胞类型泛化，这直接决定该范式对我任务的可参考程度。

[原文](https://pubmed.ncbi.nlm.nih.gov/43198529/) · [DOI](https://doi.org/10.1016/j.crmeth.2026.101696)

作者：Rui Peng, Yuanxu Gao, Yihan Chen, Jinzhuo Wang
来源标注的末位/通讯作者：Jinzhuo Wang
机构：Department of Big Data and Biomedical AI, College of Future Technology, Peking University, Beijing, China. Electronic address:

### 英文摘要

Resolving how gene regulatory networks (GRNs) change during differentiation remains challenging with single-cell transcriptomic data. To address this, we developed CellProphet, a framework that formulates dynamic GRN reconstruction as an inverse forecasting problem. Its Transformer learns directed transcription factor (TF)-target gene coefficients using temporal and TF-source masks, predicting expression in a forecasting window from a watching window of pseudotime-ordered cells. Applied across successive windows, CellProphet generates time-resolved GRNs and enables in silico perturbation analysis. Across seven BEELINE differentiation datasets, it achieved the highest mean performance across all four evaluation metrics among eleven competing methods. CellProphet identified established and candidate regulators of mouse embryonic stem cell differentiation, with multi-modal epigenomic evidence supporting predicted Nanog targets. In hematopoietic differentiation, it reconstructed dynamic regulatory trajectories and predicted cell fate changes following Gata1 and Spi1 perturbations.

---

## 5. Dose moves the output, not the accuracy: a pre-registered in-domain test of a cell-perturbation foundation model

bioRxiv · 预印本 · 2026-12-17 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：对细胞扰动基础模型 CellGemma 的浓度输入字段做预注册的域内敏感性评测，直接命中我关注的单细胞扰动基础模型与'输入字段如何影响基础模型输出'的评测方法论（与我的 padding 策略评测项目思路同构）。
- **任务与验证范围**：输入：化合物标识 + prompt 中的浓度数值（0.04–10 μM，六档）→ 输出：模型生成的基因下调集合（down-set）预测。体系：A549 细胞系（L1000 GSE70138，24 h，40 个化合物；物种摘要未明示，A549 为人源细胞系）。验证范围：仅限模型自身训练域内（in-domain）、单一细胞类型，未做跨细胞类型验证。
- **核心方法**：预注册的受控消融探针：固定化合物与随机种子、仅改变 prompt 中的浓度 token，用剂量匹配优势（同剂量 vs 异剂量一致性）、Jaccard 敏感性分解（改变剂量 vs 改变种子）并控制输出长度（1,024-token 截断子集）来检验该条件字段是否被模型当作真实剂量使用。
- **主要发现与证据**：浓度 token 被模型读取但未起剂量作用：改变剂量剧烈改变输出（0.04 vs 10 μM 的 Jaccard 0.112，远大于换种子的 0.602，40/40 化合物，控制输出长度后仍成立），但剂量匹配优势仅 0.0023（95% CI −0.0024–0.0071，单侧置换 P=0.145，23/40 化合物为正），对实测 z-score 的精度近随机且不随剂量变化（AUC 0.515，剂量趋势 −0.057）。
- **可借鉴点（研究建议）**：其「输出被移动 ≠ 精度提升」的评估分解与输出长度/截断控制值得借鉴：对我的 padding 研究可类似设计仅变 padding 的受控消融，区分「padding 被读取并移动预测」与「padding 携带序列-功能相关信息」，并控制序列长度混杂——这是我的推测性建议，论文本身未涉及 padding 或序列模型。
- **迁移边界**：原论文任务是化合物-浓度条件化的转录组扰动预测（文本 prompt 条件、生成式输出），与我的 DNA 序列→增强子活性任务在输入模态、模型与输出上均不同；「剂量 token 不起剂量作用」的结论不能外推到基因组学模型的 padding 或增强子预测。可迁移的仅是评估协议（预注册、置换检验、敏感性-精度分解、长度控制），且原证据仅限 A549 单细胞系、域内测试，无跨细胞类型或跨任务泛化的证明。
- **阅读时核实**：需核实：近随机精度（AUC 0.515）是 CellGemma 在该域内的整体失效还是仅剂量维度失效——原文是否报告 bundled A549 baseline 或非剂量条件下的精度对照，以及 dose-matching advantage 的具体相似度度量与归一化方式。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.16.774690v1) · [DOI](https://doi.org/10.64898/2026.12.16.774690)

作者：Dong, Y., Li, M., Wang, Q., Yin, M., Xie, C., Li, L.
来源标注的末位/通讯作者：Linxi Li
机构：The Second Affiliated Hospital and Yuying Children's Hospital of Wenzhou Medical University, Zhejiang Engineering Research Center for Innovation and Application

### 英文摘要

Cell-perturbation foundation models are trained on chemical screens that contain dose series, but whether the concentration written in a prompt is used as a dose has not been tested inside the model's own training domain. We pre-registered an in-domain test of CellGemma's concentration field. On the `tahoe` decoder and its bundled A549 baseline we varied only the `Concentration` value (0.04-10 uM, six points) for 40 compounds sampled from L1000 (GSE70138, A549, 24 h) and generated 546 responses: 40 compounds x 6 doses x 2 seeds (480), plus 6 third-seed pilot runs and 60 weak-control runs (10 compounds x 6 doses, seed A). The pre-registered primary endpoint asked whether the predicted down-set at dose d matched the measured response at that same dose better than at the other five doses. It did not: the mean dose-matching advantage was 0.0023 (95% CI -0.0024 to 0.0071; one-sided permutation P = 0.145; 23/40 compounds positive). The concentration field was nevertheless read. Changing the dose altered the predicted down-set far more than changing the seed (mean Jaccard 0.112 between 0.04 and 10 uM against 0.602 between seeds; 40/40 compounds), and the difference persisted after controlling for output length (J_dose 0.115 vs J_seed 0.537 among runs that reached the 1,024-token cap). Accuracy against the measured z-scores was near chance and flat across dose (mean AUC 0.515; dose trend -0.057). A concentration token that visibly moves the answer without making it more dose-specific did not function as a dose in this read-out.

---

## 6. Reference Regulatory Element-Guided Gene Expression Analysis for Mechanistic Inference of Gene Regulatory Networks

bioRxiv · 预印本 · 2026-12-16 · 相关性 6/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：REGA用参考调控元件目录从表达数据推断TF-RE-基因程序并优先化功能性调控元件，与我的调控基因组学及增强子功能注释方向直接相关。
- **任务与验证范围**：输入：基因表达数据（snRNA-seq、空间转录组、Perturb-seq 等）加参考调控元件（RE）目录；输出：TF-RE-基因调控程序、功能 RE 优先排序、TF 活性与疾病相关模块。物种/体系：摘要未明确说明物种，但 PsychENCODE 与自闭症研究提示为人脑体系。验证范围：跨 ChIP-seq、Perturb-seq、Hi-C、cis/trans-eQTL 多类基准；在 PsychENCODE snRNA-seq 中跨细胞类型（检出神经元-胶质跨细胞类型程序）；ASD 驱动 TF 经神经元 Perturb-seq 筛选与新产生的 CUT&RUN 实验验证。
- **核心方法**：REGA：以参考调控元件目录为先验、从表达数据推断 TF-RE-基因调控程序的可解释框架（具体建模范式如矩阵分解或图模型，摘要未说明）。
- **主要发现与证据**：REGA 在多基准上优于基于表达的方法及多数使用配对染色质可及性数据的方法，可优先排序功能 RE 并恢复连贯调控模块；在 PsychENCODE 中识别疾病相关模块与 TF 活性、将调控失调连接到遗传风险；ASD 驱动 TF 经实验验证。摘要未给出具体性能数字与基线明细。
- **可借鉴点（研究建议）**：（推测性建议，论文未涉及序列预测）REGA 优先排序的功能 RE 及其 RE-基因、TF-RE 关联，或可作为我序列模型预测增强子活性的正交表达层面标签或验证资源；其多模态基准验证设计（ChIP-seq、Perturb-seq、eQTL）也可借鉴为评估方案。
- **迁移边界**：REGA 从表达数据加参考目录推断网络级关系，与我的 DNA 序列到增强子活性任务输入模态与输出粒度均不同；其跨细胞类型能力限于脑 snRNA-seq 的 GRN 模块检测，不能视为序列模型跨细胞类型泛化或预训练模型 padding 影响的证据；向我的任务迁移属未验证假设。
- **阅读时核实**：REGA 对单个调控元件是否输出细胞类型分辨的定量活性或功能评分（而非仅网络边权），所用参考 RE 目录是否细胞类型通用——这决定其输出能否作为我增强子活性预测的标签或正交验证基准。

[原文](https://www.biorxiv.org/content/10.64898/2026.07.10.737848v1) · [DOI](https://doi.org/10.64898/2026.07.10.737848)

作者：Ren, L., Yu, X., Debnath, I., Xu, S., Wang, Y., Liu, Y., Duren, Z.
来源标注的末位/通讯作者：Zhana Duren
机构：Center for Computational Biology and Bioinformatics, Department of Medical and Molecular Genetics, Indiana University School of Medicine, Indianapolis, IN 46202

### 英文摘要

Regulatory genomics faces a depth-breadth gap: deep multi-omics provides regulatory detail but is difficult to scale, whereas broad expression datasets often lack the regulatory structure needed for mechanistic Gene Regulatory Network (GRN) analysis. We developed Regulatory Elements Guided Analysis (REGA), an interpretable framework that uses reference Regulatory Element (RE) catalogs to infer transcription factor (TF)-RE-gene programs from gene expression data. Across ChIP-seq, Perturb-seq, Hi-C, cis- and trans-eQTL benchmarks, REGA prioritized functional REs, improved RE-gene and TF-gene inference over expression-based methods and most methods that use paired chromatin accessibility data, and recovered coherent regulatory modules. In PsychENCODE snRNA-seq, REGA identified disease-associated modules and TF activities, linked regulatory dysregulation to genetic risk, and detected cross-cell-type neuronal-glial programs. REGA-specific driver TFs in autism spectrum disorder were validated by a neuronal Perturb-seq screen and newly generated CUT&RUN data. In spatial transcriptomics, REGA linked cell-intrinsic regulatory programs with intercellular ligand-receptor communication; in Perturb-seq, it mapped perturbation responses to trait-associated regulatory architectures. REGA enables scalable, interpretable GRN analysis across expression datasets.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-15 00:00, 2026-12-18 00:00) UTC；抓取 arxiv 40/biorxiv 174/pubmed 68 → 粗筛 26 篇 → LLM 选中 6 篇；arXiv 独立窗口 [2026-12-15 00:00, 2026-12-18 00:00) UTC
