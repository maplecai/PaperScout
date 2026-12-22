# Paper Scout 日报 2026-12-22

共推荐 **5** 篇论文。

## 1. Decoding context-dependent regulatory landscapes across cells, tissues and species

bioRxiv · 预印本 · 2026-12-21 · 相关性 8/10

**研究关联：当前课题直接相关**

- **为什么值得看**：ACESO序列模型从染色质学习细胞状态并从RNA推断，跨细胞类型/组织/物种预测可及性与变异效应，直接命中我的调控预测、细胞类型特异性泛化与virtual cell兴趣。
- **任务与验证范围**：输入→输出：Epione 输入稀疏单细胞染色质数据，输出统一的染色质分析流程（整合扩展 24 种工具、新增 8 种稀疏数据方法）；ACESO 输入染色质可及性（学习细胞状态）与 RNA 谱，输出未测细胞的虚拟可及性及变异/eQTL 效应预测。物种与体系：人（19 种胎儿及成体器官、2,038,905 个细胞核训练；人胎心 228,635 个成像细胞验证）和小鼠胚胎（跨物种）。验证范围：跨细胞类型（仅测 RNA 的细胞）、跨组织、跨物种（小鼠胚胎、连续内皮状态）；小鼠结果是否用同一模型直接迁移还是重新训练，以及评估是否在完全留出的细胞类型上进行，摘要未说明。
- **核心方法**：Epione 是整合 24 种染色质工具并新增 8 种稀疏单细胞方法的统一分析框架；ACESO 是基于序列的深度学习模型，从染色质数据学习细胞状态表征、再由 RNA 谱推断，实现虚拟染色质可及性与变异效应预测。
- **主要发现与证据**：在 228,635 个人胎心成像细胞上，仅由 RNA 预测的 eQTL 响应复现了心脏解剖结构并将性状相关变异定位到不同腔室；模型在小鼠胚胎中定位调控元件、预测内皮连续状态的可及性；并发现保守的谱系程序不保证保守的变异效应，差异由局部序列上下文驱动。摘要未给出与基线比较的量化性能指标。
- **可借鉴点（研究建议）**：（对本人研究的推测，非论文已证明）ACESO 展示了先从易测模态生成虚拟表观遗传特征、再预测调控效应的范式，或可为我在多细胞类型增强子活性预测中提供虚拟可及性特征来源，其用成像/解剖结构做外部生物学验证的思路也值得借鉴。
- **迁移边界**：原任务是以 RNA 谱为条件、在单细胞多组学层面做染色质插补与变异效应预测，与我的纯 DNA 序列→增强子活性任务输入模态不同；其跨细胞类型、跨物种的泛化是在 RNA→染色质框架内成立的，不能当作序列级增强子活性模型跨任务泛化的证据；摘要完全未涉及预训练模型 padding 或可变长度输入处理，相关可借鉴性需读原文方法部分确认。
- **阅读时核实**：ACESO 作为 sequence model 的具体输入与架构：DNA 序列窗口如何选取与编码、RNA 细胞状态以何种方式注入模型、可变长度输入是否涉及 padding 或长度对齐——摘要未说明，需在原文方法部分核实，这直接决定其对纯 sequence-to-function 建模的可借鉴程度。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.21.775554v1) · [DOI](https://doi.org/10.64898/2026.12.21.775554)

摘要提供的链接（未核验可用性）：[资源 1](https://github.com/aristoteleo/epione)

作者：Zeng, Z., Song, X., Wang, M., Mao, S., Qiu, X.
来源标注的末位/通讯作者：Zehua Zeng
机构：Stanford University

### 英文摘要

How does the same genetic variant affect different cells in a developing organism? Answering this requires inferring chromatin accessibility in cells where only RNA has been measured. Here we introduce Epione (https://github.com/aristoteleo/epione), which unifies and extends 24 chromatin tools and introduces eight methods for sparse single-cell data, and ACESO, a sequence model that learns cell states from chromatin and infers them from RNA. Trained on 2,038,905 nuclei from 19 fetal and adult organs, ACESO predicts variant effects from RNA profiles. Across 228,635 imaged cells of a human fetal heart, predicted eQTL responses recapitulated cardiac anatomy and localized trait-associated variants to distinct compartments. ACESO mapped regulatory elements across mouse embryos, predicted accessibility along continuous endothelial states, and revealed that conserved lineage programs cannot guarantee conserved variant effects, driven by local sequence context. Together, Epione and ACESO provide Virtual Embryos and Tissues with a predictive regulatory layer beyond measured chromatin accessibility.

---

## 2. Pooled Gaussian Models for Single-Cell Inference and Prediction

bioRxiv · 预印本 · 2026-12-21 · 相关性 7/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：单细胞扰动响应预测方法，直接命中我列出的single-cell perturbation研究兴趣，且与多个基础模型基线直接对比。
- **任务与验证范围**：输入：单细胞扰动筛选的表达谱（经基因程序降维表征，含单扰动效应与测量噪声估计）；输出：未测量扰动及其组合的表达响应预测。体系：人PBMC药物筛选、K562细胞两套CRISPR筛选。验证：与16个已发表方法（含深度学习及两个基于预训练基础模型嵌入的方法）在多层级任务上比较，从单扰动预测组合到全新扰动外推；是否跨细胞类型迁移训练/测试，摘要未说明。
- **核心方法**：在基因程序空间拟合池化高斯模型：单扰动效应按测量噪声向零收缩，组合效应参数化为求和效应的共享比例加各扰动专属校正，未测扰动由化学/功能相似扰动外推——属可解释的贝叶斯收缩式参数统计范式，非深度学习。
- **主要发现与证据**：在几乎所有任务上PING精度领先，且训练比深度学习基线快达10万倍；药物对预测余弦相似度0.86、RRMSE 0.49（最佳已发表方法scGen为0.80/0.56）；其逐扰动参数可解释并预测held-out组合偏离加性的方式，据此质疑单细胞基础模型在扰动预测中的现有价值。
- **可借鉴点（研究建议）**：推测性建议：我在评估预训练基因组学模型与padding影响时，应设置强简单基线（如k-mer计数加线性/收缩模型）以检验预训练是否带来真实增益，并可借鉴其分层任务设计（从已知条件到全新条件的外推）——此为对本人研究的推测，论文本身不涉及序列任务。
- **迁移边界**：原论文任务是表达谱扰动响应预测，其'基础模型价值存疑'的结论针对单细胞表达基础模型，不能直接迁移到DNA序列到增强子活性任务或padding效应评估；PBMC与K562是分别评估的数据集而非跨细胞类型泛化的证明，摘要未说明模型跨体系迁移能力；池化高斯方法依赖扰动间相似性先验，对无此结构的序列数据未必适用。
- **阅读时核实**：两个基础模型基线是仅使用冻结嵌入还是经过微调？若为冻结嵌入，'基础模型价值有限'的结论在多大程度上受嵌入使用方式限制——这直接关系到我解读预训练模型评估中基线设置是否公平。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.18.775337v1) · [DOI](https://doi.org/10.64898/2026.12.18.775337)

摘要提供的链接（未核验可用性）：[资源 1](https://github.com/pachterlab/OP_2026)

作者：Oakes, C. G., Pachter, L.
来源标注的末位/通讯作者：Lior Pachter
机构：California Institute of Technology

### 英文摘要

Predicting how cells respond to drugs and genetic perturbations, and to combinations of them, is a central goal of single-cell perturbation screens. We introduce PING (Perturbation Inference via Networked Gaussians) for such predictions. PING summarizes expression using gene programs and fits a pooled Gaussian model in which each perturbation's response is shrunk toward zero according to its measurement noise. It predicts unmeasured conditions with a single model for drugs and genes alike: a combination keeps a shared fraction of the summed single effects, plus a correction specific to each perturbation. The effect of a perturbation that was never measured is extrapolated from chemically or functionally similar measured ones. We compare PING to 16 published methods, including deep-learning methods and two that build on pretrained foundation-model embeddings. On a drug screen in human PBMCs and two CRISPR screens in K562 cells, in tasks ranging from predicting pairs from single perturbations to predicting the effects of entirely new perturbations, PING is the most accurate method on nearly every task while training up to 100,000 times faster than the deep-learning baselines. On drug pairs predicted from single drugs, for example, PING reaches cosine similarity 0.86 and RRMSE 0.49, against 0.80 and 0.56 for the best published method, scGen. Its parameters correspond to interpretable gene programs and belong to individual perturbations, so the fitted model shows how each drug's or gene's effect changes in combination, and these per-perturbation changes predict how held-out pairs depart from additivity. These results raise questions about the current value of single-cell foundation models for predicting perturbation responses. PING is implemented as a Python package, available at https://github.com/pachterlab/OP_2026 together with the notebooks reproducing every figure and table.

---

## 3. SEAReg decodes multi-scale chromatin regulation from spatial epigenomics data across diverse tissues, modalities and developmental stages

bioRxiv · 预印本 · 2026-12-21 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：图表示学习整合空间表观基因组、序列与TF motif，做增强子优先排序和表观信号插补，属于计算调控基因组学，与我的增强子/表观特征建模间接相关。
- **任务与验证范围**：输入：空间分辨的表观数据（染色质可及性及 H3K27ac/H3K4me3/H3K27me3 信号）、基因组峰、TF motif 与序列信息；输出：组织位点-峰-motif 的联合嵌入及下游分析（空间表观域识别、表观信号插补、TF 活性推断、空间调控程序发现、候选增强子优先化与 TF-增强子-靶基因关系推断）。体系：小鼠胚胎发育、出生后小鼠脑、人扁桃体（含 B 细胞状态）。验证范围：跨组织、跨模态、跨发育阶段的应用展示；摘要未说明定量基线比较与跨细胞类型留出验证细节。
- **核心方法**：多关系异构图表示学习框架，将组织空间位点、基因组峰与 TF motif 作为异构节点联合嵌入共享潜在空间（异构图嵌入/图神经网络范式）。
- **主要发现与证据**：SEAReg 在小鼠胚胎、出生后脑与人扁桃体数据上划分空间表观域并识别域相关调控特征与 motif-peak 空间关联模式；跨模态分析（可及性+H3K27ac）优先化候选增强子并推断 TF-增强子-靶基因关系，H3K4me3/H3K27me3 提供靶基因染色质状态佐证；跨阶段整合揭示胚胎脑 pallial 发育调控元件的时空模式。摘要未给出定量性能指标或基线对比。
- **可借鉴点（研究建议）**：（推测性借鉴）其将序列级 motif 特征与多模态表观信号在统一嵌入空间对齐、并以跨模态信号一致性优先化增强子的思路，或可启发我在增强子活性预测中融合虚拟表观遗传特征与序列表示的多模态建模；此为我的推测，论文本身未做序列到功能的端到端预测。
- **迁移边界**：SEAReg 依赖空间分辨的表观信号作为输入，核心任务是空间域识别与调控程序解析，而非从裸 DNA 序列预测增强子活性；其序列信息仅以 motif 级特征进入图结构，不涉及预训练序列模型的 padding 效应或序列到函数建模。跨组织/跨发育阶段的泛化是在空间表观分析任务上展示的，不能视为序列级增强子活性预测跨细胞类型泛化的证据。
- **阅读时核实**：序列信息在 SEAReg 图中究竟如何编码——是仅通过 motif-PWM 匹配作为节点/边特征，还是包含核苷酸级序列表示？这直接决定其方法对我序列到功能任务的可借鉴深度。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.18.775202v1) · [DOI](https://doi.org/10.64898/2026.12.18.775202)

作者：Xie, M., Dang, D., Dong, K., Zhang, S.-W., Zhang, S.
来源标注的末位/通讯作者：Shihua Zhang
机构：Academy of Mathematics and Systems Science

### 英文摘要

Linking tissue organization to regulatory elements and transcription factors (TFs) remains challenging using spatial epigenomic data. Here, we present SEAReg, a multi-relational heterogeneous graph representation-learning framework that integrates spatial, epigenomic and sequence information to jointly embed tissue spots, genomic peaks and TF motifs in a shared latent space. SEAReg supports diverse spatial epigenomic analyses, including spatial domain identification, epigenomic signal imputation, inference of putative TF activity and spatial regulatory-program discovery. We apply SEAReg to spatial epigenomic datasets spanning mouse embryonic development, the postnatal mouse brain and the human tonsil, encompassing chromatin accessibility and profiles of H3K27ac, H3K4me3 and H3K27me3. SEAReg delineates spatial epigenomic domains, identifies domain-associated regulatory features, and reveals distinct spatial patterns of motif-peak associations across tissue interfaces. Cross-modality analysis of chromatin accessibility and H3K27ac prioritizes candidate enhancers and identifies putative TF-enhancer-target gene relationships in the postnatal mouse brain, while H3K4me3 and H3K27me3 profiles provide additional evidence for the chromatin states of target genes. Analysis of human tonsil reveals spatial regulatory programs associated with distinct B-cell states and receptor gene expression. Cross-stage integration of spatial chromatin accessibility data reveals spatiotemporal patterns of regulatory elements associated with pallial development in the embryonic mouse brain. Together, SEAReg provides a unified framework for decoding multi-scale chromatin regulation across tissue regions, cellular states and developmental stages.

---

## 4. Data Leakage and Evaluation Bias in Protein Function Prediction with Protein Language Models

bioRxiv · 预印本 · 2026-12-21 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：虽是蛋白语言模型领域，但其对预训练语料数据泄漏、基准评估偏差、短序列性能下降的系统量化，与我评估基因组基础模型（padding/长度效应）的active project在方法论上高度呼应。
- **任务与验证范围**：输入：COG 2024 数据库中的单结构域蛋白序列；输出：蛋白功能预测（以 Hit@k 评估）。体系为蛋白质序列，非 DNA/细胞类型体系。验证范围：按与训练集及预训练语料（UniRef90）的序列一致性分层，对比 PLM 嵌入模型与比对工具 DIAMOND，并做长度分层分析；是否跨数据集/跨物种验证摘要未说明。
- **核心方法**：受控重评估范式：以 Hit@k 替代多标签 F1，按序列一致性对训练集与预训练语料显式分层去混淆，对比基于 ProteinBERT 嵌入的余弦相似度模型与比对基线 DIAMOND。
- **主要发现与证据**：在泄漏感知、单标签评估下，ProteinBERT 余弦相似度模型在 twilight-zone 蛋白上不及 DIAMOND；两种方法在预训练语料低一致性蛋白上均退化；PLM 分类器在短蛋白上出现比对工具没有的显著性能下降，提示现有基准可能高估 PLM 鲁棒性（摘要未给出具体数值）。
- **可借鉴点（研究建议）**：对我的研究的推测性建议：评估预训练基因组学模型预测增强子活性时，可借鉴其'预训练语料一致性分层 + 序列长度分层'协议，检验 DNA 模型的 padding/短序列退化是否同样存在——这是待验证的迁移假设，论文本身未涉及 DNA。
- **迁移边界**：原论文任务为氨基酸序列的蛋白功能注释，与我的 DNA 增强子活性/虚拟表观遗传特征任务在序列类型、标签体系、细胞类型维度上均不同；可迁移的是评估协议设计（泄漏控制、长度分层、单标签指标），而非'PLM 不及比对工具'或'短序列退化'的结论本身；跨细胞类型泛化摘要未涉及，不应视为已证明。
- **阅读时核实**：短蛋白性能下降是否被归因到 padding/定长输入处理（如 padding token 参与注意力或截断）而非短蛋白功能类别分布差异这一混杂因素？作者用什么分析区分这两种解释？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.18.775253v1) · [DOI](https://doi.org/10.64898/2026.12.18.775253)

作者：Nishiwaki, H., Wong, L.
来源标注的末位/通讯作者：Hibiki Nishiwaki
机构：National University of Singapore

### 英文摘要

Protein language models (PLMs) have been widely reported to outperform traditional alignment-based methods for protein function prediction, even for sequences in the "twilight zone" of low sequence identity. However, these claims rest on evaluation protocols that may systematically inflate performance through two mechanisms: multi-label bias in the F1-score and data leakage from pretraining corpora. Recent work has begun to quantify leakage in property prediction and protein-protein interaction tasks, but its consequences for protein function prediction remain under-examined. We conducted a controlled reevaluation using single-domain proteins from the COG 2024 database, the Hit@k metric, and explicit stratification by sequence identity to both the training set and the PLM pretraining corpus (UniRef90). In this setting, a simple cosine-similarity model using ProteinBERT embeddings underperformed relative to the alignment-based tool DIAMOND for twilight-zone proteins. Moreover, both methods exhibited degraded performance on proteins with low identity to the pretraining set--a finding that complicates the interpretation of PLM gains as evidence of learned biological principles rather than memorization. A follow-up analysis revealed an additional, unrecognised limitation: PLM-based classifiers suffer a marked performance drop on short proteins that alignment tools do not share. These results suggest that existing function-prediction benchmarks may overstate the robustness of PLM-based methods and highlight the need for single-label, leakage-aware, and length-stratified evaluation protocols.

---

## 5. A quantitative law for predicting genetic perturbation responses from fewer measurements

bioRxiv · 预印本 · 2026-12-21 · 相关性 6/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：关于基因扰动转录响应的可预测性与实验覆盖度的定量框架，直接命中我 research_interests 中的 single-cell perturbation 方向。
- **任务与验证范围**：输入：扰动图谱中已测量的敲降转录响应、遗传依赖注释、蛋白复合物伙伴注释；输出：新增测量预期预测收益的定量预测（伙伴覆盖定律）与实验设计指南。物种摘要未说明；体系涉及四个细胞系的扣留实验、跨七种细胞类型的九个数据集，以及一次独立回顾性全基因组筛选。验证在扰动响应任务内跨多个细胞类型与数据集，但与序列→功能任务无关。
- **核心方法**：Quorum 定量实验设计框架：将敲降转录响应分解为沿共同响应方向的幅度与正交方向，推导连接响应共享程度与实验覆盖率的伙伴覆盖定律，用于预测新增测量的边际收益（统计建模范式，非深度学习）。
- **主要发现与证据**：遗传依赖信息决定响应幅度、已测复合物伙伴决定响应方向；扣留伙伴响应使复合物成员的方向恢复下降 80-90%（四个细胞系）；覆盖定律的收益预测在九个数据集、七种细胞类型的 58 个伙伴数组中 53 组落入观测 95% 置信区间；按预期增益选择敲降比随机选择少 35-51% 的敲降即可达到同等方向恢复；补全复合物伙伴覆盖预计仅能恢复 3.4-6.1% 的缺失方向。
- **可借鉴点（研究建议）**：推测性启发（非论文结论）：其「量化新增测量对跨情境预测的边际收益」思路，或可启发我思考增强子活性图谱的细胞类型采样设计——即先测量哪些细胞类型最能提升跨细胞类型序列→功能泛化，但论文本身不涉及序列模型。
- **迁移边界**：原论文任务是敲降扰动转录响应的覆盖-预测关系与实验设计，输入为扰动上下文与注释而非 DNA 序列，输出为响应向量与收益预测；我的任务是序列→增强子活性及预训练模型 padding 效应，输入模态与预测对象均不同。其跨七种细胞类型的结论仅在扰动响应共享情境下证明了覆盖定律，不能视为序列模型跨细胞类型泛化或训练数据采样策略的已证明结论；padding 影响完全在论文范围之外。
- **阅读时核实**：待核实：「方向恢复」（direction recovery）的具体度量定义（如余弦相似度还是子空间角度）及 95% 置信区间校准的统计流程——80-90% 下降幅度与 53/58 组校准等核心数字是否对该度量选择敏感。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.18.775408v1) · [DOI](https://doi.org/10.64898/2026.12.18.775408)

作者：Deng, L., Wen, J.
来源标注的末位/通讯作者：Jiayu Wen
机构：John Curtin School of Medical Research, Australian National University

### 英文摘要

Perturbation atlases cannot measure every knockdown in every cellular context. A central challenge is to determine which additional measurements will improve prediction and by how much. Here we introduce Quorum, a framework that links molecular response sharing and experimental coverage to the expected predictive gains from new measurements. Decomposing transcriptional responses into magnitude along a common response and orthogonal direction reveals distinct determinants: genetic dependencies inform magnitude, whereas measured complex partners inform direction. Withholding partner responses reduced direction recovery among complex members by 80-90% in four cell lines despite unchanged annotations. We derive a partner-coverage law that distinguishes insufficient coverage from limited shared information and forecasts gains from additional partner measurements. Recovery forecasts fell within observed 95% confidence intervals in 53 of 58 partner-count groups across nine datasets spanning seven cell types. In an independent retrospective genome-wide screen, selection by expected gain achieved matched direction recovery with 35-51% fewer knockdowns than random selection. Completing partner coverage of assigned molecular complexes was predicted to recover only 3.4-6.1% of missing direction, while shared transcriptional programmes revealed opportunities for complementary measurements. Quorum turns perturbation predictability into a quantitative guide for experimental design, identifying which measurements can expand the predictive reach of an atlas and where complementary information is needed.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-19 00:00, 2026-12-22 00:00) UTC；抓取 arxiv 1/biorxiv 103/pubmed 14 → 粗筛 37 篇 → LLM 选中 5 篇；arXiv 独立窗口 [2026-12-19 00:00, 2026-12-22 00:00) UTC
