# Paper Scout 日报 2026-12-25

共推荐 **10** 篇论文。

## 1. 3D-SC-EG Profiler: integration of 3D chromatin and single-cell epigenomic profiles to define sub-population specific enhancer-gene regulatory interactions

bioRxiv · 预印本 · 2026-12-22 · 相关性 8/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：用监督机器学习整合3D染色质结构与单细胞可及性来预测增强子-基因配对及亚群特异性调控活性，直接命中细胞类型特异性增强子建模与跨细胞类型泛化问题。
- **任务与验证范围**：输入：3D染色质架构（层级化染色质接触）、基因组距离、增强子-启动子共可及性、单细胞染色质可及性谱 → 输出：功能耦合的增强子-基因配对预测，以及特定细胞亚群中优先活跃的调控关系。物种摘要未说明；细胞体系为多种细胞环境/亚群（具体组织与细胞类型摘要未说明）。验证范围：跨细胞类型的基准测试（与多源互补调控证据比对）及跨多个细胞环境的应用，含染色质组织与谱系相关活性的生物学一致性恢复；是否采用留一细胞类型式外推验证摘要未说明。
- **核心方法**：监督式机器学习模型融合层级化染色质接触、基因组距离与增强子-启动子共可及性等特征，学习跨细胞类型的增强子-基因配对规则；再利用群体解析的单细胞可及性模式推断亚群偏好性调控活性。
- **主要发现与证据**：基准测试显示在多源互补调控证据上改进了增强子-基因配对，并恢复生物学一致的染色质组织模式与谱系相关调控活性；跨细胞环境应用表明细胞解析组件可利用细胞间可及性变异揭示背景依赖的增强子活性与靶基因关联（摘要未给出具体量化指标与基线方法名称）。
- **可借鉴点（研究建议）**：（推测性建议）其亚群分辨率的增强子活性与靶基因关联图谱，或可作为我跨细胞类型增强子活性预测的更细粒度评估参考，提示'细胞类型'标签本身存在亚群内异质性——这是对我研究的启发，非论文已验证的结论。
- **迁移边界**：原论文输入为3D染色质与单细胞可及性数据（非DNA序列），任务是增强子-基因配对与亚群调控活性推断；我的任务是基于序列（虚拟表观遗传特征、预训练模型、padding）预测游离型增强子活性。论文不涉及序列建模或预训练模型padding；其'跨细胞类型泛化'仅指配对规则层面，不能当作序列模型跨细胞类型活性预测泛化的证据；亚群级结论依赖单细胞数据，迁移到群体级活性标签需谨慎。
- **阅读时核实**：监督模型的正负训练标签（功能耦合的增强子-基因对）如何定义，其'跨细胞类型可泛化'结论是否经留一细胞类型式外推验证，还是仅在训练分布内的细胞类型上评估？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.21.775735v1) · [DOI](https://doi.org/10.64898/2026.12.21.775735)

作者：Graziano, G., Salviato, E., Buffa, F., Ferrari, F.
来源标注的末位/通讯作者：Francesco Ferrari
机构：IFOM, the FIRC Institute of Molecular Oncology

### 英文摘要

Enhancers are distal non-coding regulatory elements whose context-specific activation is essential for establishing cell identity. Their activity is constrained by the three-dimensional (3D) organization of chromatin, which enables communication between enhancers and distant target genes. Although single-cell epigenomic technologies enable high-resolution mapping of enhancer activity across cellular sub-populations, two related challenges remain: robustly identifying which enhancer-gene pairs are functionally coupled and resolving the subpopulations in which these regulatory relationships are preferentially active. Here, we present 3D-SC-EG Profiler, a computational framework integrating 3D chromatin architecture with single-cell chromatin accessibility to address these complementary tasks. First, a supervised machine-learning model combines hierarchical chromatin contacts, genomic distance, and enhancer-promoter co-accessibility to learn generalizable principles of enhancer-gene pairing and identify functionally plausible interactions across cell types. Second, population-resolved accessibility patterns predicted interactions with preferential regulatory activity in specific cellular subpopulations. Benchmarking demonstrates improved enhancer-gene pairing across complementary sources of regulatory evidence, alongside recovering of biologically coherent patterns of chromatin organization and lineage-associated regulatory activity. Application of the framework across distinct cellular contexts illustrates how its cell-resolved component can leverage cell-to-cell variation in chromatin accessibility to reveal context-dependent patterns of enhancer activity and target-gene association, providing a finer-grained view of regulatory programs beyond population-level aggregation.

---

## 2. Systematic identification of cell-specific transcription factor activity and binding site mapping in 1644 human ENCODE chromatin accessibility datasets

bioRxiv · 预印本 · 2026-12-22 · 相关性 8/10

**研究关联：当前课题直接相关**

- **为什么值得看**：gkmPWM从训练于ENCODE全部染色质可及性数据的gkm-SVM/DNN中提取功能性TFBS，系统预测跨ENCODE样本的细胞/组织特异性增强子活性，与我的跨细胞类型增强子活性预测项目高度契合。
- **任务与验证范围**：输入：调控 DNA 序列（以 ENCODE 染色质开放区域为正例）；标签：ENCODE 4 全套染色质开放性数据（1644 个）及 TF ChIP-seq；输出：细胞/组织特异的调控（增强子）活性预测，以及核苷酸分辨率的基因组-wide TFBS 图谱。体系：人。验证范围：覆盖全部 ENCODE 细胞/组织样本，并验证 TFBS 特征与基因表达、疾病变异效应的关联；是否评估跨细胞类型泛化（训练外细胞类型）摘要未说明。
- **核心方法**：逐数据集训练 gkm-SVM 与 DNN 序列分类器，用 gkmPWM 从 gkm-SVM 权重中提取类 PWM 的 TFBS 基序，并提出 gkm-DNN 混合模型（gkm-SVM 输出/特征与 DNN 结合）。
- **主要发现与证据**：gkmPWM 提取的 TFBS 特征可预测表达与疾病影响；gkm-SVM 与 DNN 精度相当，据此推断多数 TF 协同对位点间距与取向依赖较弱；gkm-DNN 混合模型性能优于两者（摘要未给出具体指标数值与基线数字）；产出核苷酸分辨率全基因组 TFBS 图谱资源。
- **可借鉴点（研究建议）**：对我研究的推测性建议：'逐细胞类型训练序列模型、再从模型权重提取虚拟基序/特征'的范式可迁移到虚拟表观遗传特征的设计；gkm-SVM 与 DNN 精度相当也提示增强子预测应纳入 k-mer 类强基线作对照——此为迁移设想，非论文已证明的结论。
- **迁移边界**：原论文任务是染色质开放性的逐数据集二分类与 TFBS 提取，非增强子活性的定量回归，也未涉及预训练模型或 padding 策略；其'覆盖全部 ENCODE 样本'指训练广度，不等于跨细胞类型泛化已被验证；gkmPWM 依赖 gkm-SVM 权重结构，能否迁移到预训练 transformer 类模型需另行验证。
- **阅读时核实**：1644 个数据集是各自独立训练的二分类器还是共享参数的多任务模型？原文是否评估了在训练集之外细胞类型上的泛化性能，还是仅在各数据集内部做峰区/背景判别？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.20.770038v1) · [DOI](https://doi.org/10.64898/2026.12.20.770038)

作者：Shigaki, D., Yang, Y., Eng, N. W. L., Beer, M. A.
来源标注的末位/通讯作者：Michael A. Beer
机构：Johns Hopkins University

### 英文摘要

Although the activity of regulatory DNA can be predicted with machine learning, identifying functional transcription factor binding sites (TFBS) within specific elements remains a significant challenge. We present a novel algorithm, gkmPWM, to extract TFBS from machine learning models trained on regulatory DNA sequence. We train gkm-SVM models and deep neural networks (DNNs) on the full set of ENCODE 4 chromatin accessibility and TF ChIP-seq data and show that gkmPWM identifies TFBS features predictive of expression and disease impact. While the comparable accuracy of gkm-SVM and DNNs implies that most TF cooperativity depends weakly on spacing and orientation of TFBS, we also introduce a novel gkm-DNN hybrid model with superior performance. Finally, we generate nucleotide resolution genome-wide maps of predicted TFBS as a resource for future studies of regulatory elements. These features present a systematic combinatorial map of regulatory sequence features which predict cell/tissue-specific enhancer activity across all ENCODE samples.

---

## 3. Recovering high-fidelity DNA methylation profiles from low-depth whole-genome bisulfite sequencing data with ASAHI

bioRxiv · 预印本 · 2026-12-23 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：自监督transformer对全基因组甲基化谱去噪与填补，并在未见过的供体和细胞类型上泛化，直接对应我关注的表观基因组特征建模与跨细胞类型泛化问题。
- **任务与验证范围**：输入：低深度 WGBS 产生的含缺失与噪声的逐 CpG 甲基化谱；输出：基因组范围去噪并插补后的高保真甲基化谱。物种摘要未说明（数据来自覆盖 39 种细胞类型的深度测序大队列）。验证范围：由深度数据下采样模拟低深度谱，在未见过的供体与细胞类型上评估，并在独立 WGBS 数据集上做零重训练泛化验证。
- **核心方法**：基于基因组切片（slice-based）输入的自监督 Transformer，对低深度 WGBS 甲基化谱进行联合去噪与插补。
- **主要发现与证据**：在多档测序深度下，ASAHI 于未见供体与细胞类型上均优于现有基线（摘要未给出具体性能数值）；可将甲基化方差恢复至接近匹配的高深度参考水平，并更好保留细胞类型特异性 DMR 的甲基化模式；无需重训练即可泛化至独立 WGBS 数据集。
- **可借鉴点（研究建议）**：其以高深度参考谱为监督的自监督去噪/插补范式，或可用于生成或校正增强子活性预测中虚拟表观遗传特征的输入质量（这是对我研究的推测，论文本身不涉及增强子任务）。
- **迁移边界**：原论文任务是甲基化谱的信号恢复（去噪+插补），与我的 DNA 序列到增强子活性的 sequence-to-function 任务不同；其跨供体、跨细胞类型泛化仅在甲基化插补语境下验证，不能当作增强子活性预测跨细胞类型泛化的证据；论文完全不涉及预训练序列模型的 padding 处理，任何迁移需自行实验验证。
- **阅读时核实**：slice-based 输入表示中未覆盖或缺失的 CpG 位点具体如何编码（mask、padding 还是显式缺失标记），以及该编码方式对去噪效果与方差恢复的影响是否有消融证据？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.22.776055v1) · [DOI](https://doi.org/10.64898/2026.12.22.776055)

摘要提供的链接（未核验可用性）：[资源 1](https://github.com/ylaboratory/ASAHI%7D%7Bhttps://github.com/ylaboratory/ASAHI%7D)

作者：Singh, J., Yao, V.
来源标注的末位/通讯作者：Vicky Yao
机构：Rice University

### 英文摘要

Whole-genome bisulfite sequencing (WGBS) libraries are often sequenced at low depth to limit cost, leading to missing or noisy per-CpG methylation estimates. Minimum read-depth thresholds are commonly recommended for reliable downstream analyses, such as differentially methylated region (DMR) calling. However, filtering poorly covered CpGs can discard informative sites, whereas retaining them risks introducing unreliable measurements. Existing denoising and imputation methods can improve low-depth methylomes but often fail to preserve genuine biological variation. We introduce ASAHI, a slice-based, self-supervised transformer model that jointly denoises and imputes genome-wide methylation profiles from low-depth WGBS data. Using low-depth profiles simulated from a large, deeply sequenced cohort spanning 39 cell types, we demonstrate that ASAHI outperforms state-of-the-art baselines across sequencing depths when evaluated on unseen donors and cell types. ASAHI also generalizes to an independent WGBS dataset without any retraining. Crucially, ASAHI restores methylation variance toward matched high-depth reference levels and better preserves methylation patterns at cell-type-specific DMRs. These results establish ASAHI as a framework for recovering high-fidelity methylation profiles from shallow WGBS libraries, enabling more reliable biological discovery. \textbf{Code availability:} \href{https://github.com/ylaboratory/ASAHI}{https://github.com/ylaboratory/ASAHI}

---

## 4. Bulk2STATE extends single-cell perturbation modelling to bulk transcriptomes

bioRxiv · 预印本 · 2026-12-23 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：将STATE虚拟细胞模型扩展到bulk转录组以预测扰动响应，直接对应我关注的virtual cell与single-cell perturbation方向。
- **任务与验证范围**：输入：bulk 转录组（同时充当细胞状态输入与扰动监督信号）→ 输出：细胞扰动响应预测。体系：细胞系基准与免疫细胞基准，另覆盖多个公共扰动研究中的多样生物学场景；物种摘要未说明。验证范围限于扰动响应预测任务内的跨数据粒度（bulk vs 单细胞）比较，未涉及 DNA 序列层面任务。
- **核心方法**：在 STATE 虚拟细胞模型外构建生成式框架（Bulk2STATE），将 bulk 转录组转化为可替代单细胞数据的输入与监督信号，实现跨数据粒度的扰动响应建模。
- **主要发现与证据**：细胞系基准中，用独立 bulk 数据生成的输入替换实测单细胞输入后，STATE 预测性能得以保持；免疫细胞基准中达到与单细胞流程相当的精度；摘要未给出具体性能数值或基线细节。
- **可借鉴点（研究建议）**：其'用生成式虚拟输入替换实测数据、并以下游预测性能不降作为验证标准'的范式，可启发我评估虚拟表观遗传特征替代实测 track 训练增强子活性模型的可行性——这是我的推测，论文并未在表观或序列任务上验证此点。
- **迁移边界**：原论文工作在转录组表达空间做扰动响应预测，与我的 DNA 序列→增强子活性任务在输入表示与输出目标上均不同；'虚拟输入可无损替换实测输入'仅在扰动预测、细胞系/免疫细胞场景内得到验证，不能外推为虚拟表观特征在 sequence-to-function 模型中的可替换性，也与预训练基因组学模型的 padding 问题无直接关联。
- **阅读时核实**：Bulk2STATE 从 bulk 生成替代输入时，生成目标的具体粒度是什么（伪单细胞表达谱还是细胞状态嵌入），且'性能保持'的结论是否在与原 STATE 相同的基准数据与评估指标下得出？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.22.776085v1) · [DOI](https://doi.org/10.64898/2026.12.22.776085)

作者：Liang, Q., Guo, X., Lyu, Q. R.
来源标注的末位/通讯作者：Qing Rex Lyu
机构：Chongqing University

### 英文摘要

Virtual cell models such as the STATE model provide a tool for predicting cellular responses to perturbations. However, the reliance on single-cell data limits their ability to use extensive bulk transcriptomic resources. Here we introduce Bulk2STATE, a generative framework that enables STATE to predict perturbation responses using bulk transcriptomes as both cellular inputs and perturbation supervision. In the cell line benchmark, replacing measured single-cell inputs with Bulk2STATE generations from independent bulk datasets preserves the predictive performance of STATE. Bulk2STATE also adapts STATE using measured bulk perturbation responses. In the immune cell benchmark, it achieves prediction accuracy comparable to the single-cell workflow. Bulk2STATE predicts responses in diverse biological contexts across public perturbation studies. These results support applications in systems lacking single-cell data. Our framework bridges conventional bulk transcriptomic resources and virtual cell models, expanding the scope of computational perturbation studies.

---

## 5. Decoding context-specific DNA methylation from local chromatinacross human tissues and cancers

bioRxiv · 预印本 · 2026-12-23 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：用局部染色atin特征条件化紧凑序列解码器预测跨细胞类型和癌症的甲基化，其'序列+虚拟表观特征跨上下文泛化'范式与我的增强子活性预测项目思路直接相通。
- **任务与验证范围**：输入：DNA 序列 + 10-kb 局部染色质特征（含 ATAC-seq、等位基因特异性可及性）→ 输出：单 CpG 位点甲基化预测，附带调控变异效应预测。体系：人类，覆盖 38 种细胞类型、外部样本、同供体组织对及 404 例 TCGA 肿瘤（23 种癌型）。验证明确跨细胞类型/跨上下文：免重训练外推 19/19 外部样本、20/20 同供体组织对、未见癌种谱系；训练/测试划分细节与所用染色质标记全集摘要未说明。
- **核心方法**：染色质条件化的紧凑序列解码器（ChromaMethyl，0.31–1.54M 参数）：以目标 CpG 周围 10-kb 局部染色质邻域为条件信号解码单 CpG 甲基化，属'序列+表观特征条件化'的判别/回归范式。
- **主要发现与证据**：0.31–1.54M 染色质条件化小模型在 38 种细胞类型上超过 40–78M 纯序列大模型及匹配的 10-kb 纯序列对照；免重训练即在外部样本（19/19）与同供体组织对（20/20）上胜过染色质匹配的梯度提升基线；TCGA 上对未见癌种谱系泛化（rho=0.841），16/16 例 BRCA 供体 AUROC 0.939 对比逐供体重训 DeepMethylation 的 0.796；等位基因特异性 ATAC 使调控变异预测达 r=0.650。扰动与稀疏性实验指出急性 24-h 染色质丢失、稀疏单细胞 ATAC 与癌内患者异质性下的局限。
- **可借鉴点（研究建议）**：（对本研究为推测，非论文已证明结论）'小模型+局部表观条件信号胜过大纯序列模型、且免重训练跨上下文泛化'提示：虚拟表观遗传特征或可作为类似的条件输入提升跨细胞类型增强子活性预测——但虚拟特征为预测所得、噪声水平高于实测染色质，实际收益需自行验证。
- **迁移边界**：本文条件信号为实测染色质、输出为甲基化；我的任务以虚拟（预测）表观特征为输入、增强子活性为输出，特征可靠性与输出目标均不同，'条件化优于纯序列'与跨细胞类型免重训练泛化不能视为在我的任务上已成立。论文完全不涉及预训练基因组学模型的 padding 处理，padding 相关结论不可迁移。
- **阅读时核实**：ChromaMethyl 与 40–78M 纯序列基线及 10-kb 匹配对照的比较协议是否公平（训练数据、窗口定义、评估划分是否一致），即'染色质条件化小模型胜过大模型'是否排除了基线欠训或数据不匹配等混杂因素。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.16.774684v1) · [DOI](https://doi.org/10.64898/2026.12.16.774684)

作者：Ding, Z., Xu, Y., Qin, Y. et al. (20 authors)
来源标注的末位/通讯作者：Tianchi LU
机构：The Hong Kong Polytechnic University

### 英文摘要

DNA sequence provides a baseline for methylation prediction, whereas local chromatin profiles contain information about tissue and tumour state. We investigated whether combining these inputs supports single-CpG prediction across biological contexts. Because DNA methylation and local chromatin are bidirectionally coupled at steady state, we asked how well a 10-kb chromatin neighbourhood predicts context-specific single-CpG methylation. Conditioning compact sequence decoders (ChromaMethyl, 0.31-1.54 M parameters) on local chromatin outperformed 40-78 M sequence-only models across 38 human cell types and exceeded a matched 10-kb sequence-only control. Without retraining, ChromaMethyl outperformed a chromatin-matched gradient-boosted baseline across 19/19 external samples and recovered differential methylation direction across 20/20 within-donor tissue pairs. Supplying allele-specific chromatin accessibility improved regulatory variant prediction over sequence-only and ATAC-conditioned baselines (r = 0.650). Across 404 TCGA tumours (23 cancer types), an ATAC-conditioned decoder generalized to unseen cancer lineages ({rho} = 0.841), captured cross-sample variation on top variable CpGs (r = 0.399), and outperformed per-donor retrained DeepMethylation across 16/16 BRCA donors (AUROC 0.939 versus 0.796). Perturbation and sparsity tests identify limitations under acute 24-h chromatin loss, sparse single-cell ATAC-seq and within-cancer patient heterogeneity.

---

## 6. Hidden severe-response tails in single-cell perturbation atlases: a measured tail-risk dimension for perturbation consequence and CRISPR safety

bioRxiv · 预印本 · 2026-12-22 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：在单细胞扰动图谱上评估虚拟细胞模型对尾部严重响应的预测能力并发现其失效，直接命中我在single-cell perturbation与virtual cell方向的研究兴趣。
- **任务与验证范围**：输入：单细胞扰动图谱（Replogle 2022 K562 必需基因筛选及一个全基因组筛选）中基因扰动后的单细胞转录响应；输出：基于「重度细胞比例」的尾部风险度量及 sgRNA 安全性预警工具。体系：人 K562 为主，摘要称信号可跨细胞系复现但未列明具体细胞系。验证范围：跨细胞系复现、全基因组筛选再验证（Spearman 0.43）、去细胞周期混杂、15 条已发表 sgRNA 基准测试；四个虚拟细胞模型的具体名称摘要未说明。
- **核心方法**：从实测单细胞扰动转录组构造分布尾部统计量（重度细胞比例）作为风险维度，用对实测特征库的检索式预测替代生成式虚拟细胞模型来预测尾部风险，再与序列扫描整合为 sgRNA 安全预警工具。
- **主要发现与证据**：均值良性但尾部高风险的基因确实存在：71 个基因 n_DEG ≤ 100 却有 ≥2 倍于对照的重度细胞比例、富集纺锤体组装检查点（PPRCC1 均值仅 97 DEG 但 65.6% 细胞重度受损），信号去混杂后跨细胞系复现；四个虚拟细胞模型几乎不携带尾部信息（Spearman ≤ 0.27），而对实测特征的检索预测达 AUROC 0.90–0.95。
- **可借鉴点（研究建议）**：对我的研究的推测性建议：评估虚拟表观遗传特征/增强子活性预测时可补充分布层面保真度检验（模型是否只拟合均值而丢失罕见高活性状态），并设置检索式基线对照；此为方法层面的启发，论文本身未涉及序列到功能任务。
- **迁移边界**：原论文处理的是扰动单细胞转录组的尾部风险与 CRISPR 安全，输入模态与输出均不同于我的 DNA 序列→增强子活性任务；「虚拟模型丢失尾部信息」仅针对其测试的四个虚拟细胞模型，不能外推到预训练基因组学模型或 padding 影响；其跨细胞系复现是扰动签名层面的证据，不构成任何模型跨细胞类型泛化的证明。
- **阅读时核实**：「重度细胞」的操作性定义（判定阈值、所用基因集）具体是什么？71 个隐藏风险基因的鉴定与检索 AUROC 0.90–0.95 对该阈值/定义的选择有多稳健？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.20.775628v1) · [DOI](https://doi.org/10.64898/2026.12.20.775628)

作者：cai, w., zeng, l., yang, w. et al. (11 authors)
来源标注的末位/通讯作者：haibao zhu
机构：shantou university

### 英文摘要

Assessing the functional consequence of an off-target cut is central to sgRNA evaluation. DNA-level assays (GUIDE-seq, CIRCLE-seq, Digenome-seq) catalog where a guide cuts, not what a cut does. Shifting from the mean to the tail, we test whether functionally damaged cell subpopulations can read out sgRNA safety. In the Replogle 2022 K562 essential screen, 71 hidden-risk genes had benign means (n_DEG no more than 100) but at least twice the control severe-cell fraction, enriched in spindle assembly checkpoint machinery. The flagship PPRC1 is graded moderate by its mean (97 DEG) yet 65.6% of its cells are severely disrupted; the program re-emerges in a genome-wide screen (Spearman 0.43). The signature survives cell-cycle confound removal and replicates across cell lines. Four virtual-cell models carry little tail information (Spearman at most 0.27); retrieval over measured signatures predicts tail risk (AUROC 0.90-0.95). We integrate these profiles with sequence scanning in a warning tool benchmarked on fifteen published sgRNAs.

---

## 7. When Should Gene Semantics Correct Graph-Based Perturbation Predictions?

arXiv · 预印本 · 2026-12-23 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：面向单细胞扰动预测的图-语义路由框架，属于我关注的single-cell perturbation预测方法。
- **任务与验证范围**：输入：已测扰动条件下的单细胞基因表达响应、基因共表达/功能关系图、冻结的文本语义嵌入；输出：未测扰动条件的基因表达响应预测。物种与细胞体系摘要未说明（仅提及六个基准数据集）。验证范围为六个基准数据集（Systema 评测、三种子、20-DE 相关性），本质是跨条件外推；是否跨细胞类型或跨物种泛化摘要未说明。
- **核心方法**：GSR：在拓扑感知的图响应预测模型之上，将冻结文本语义经零初始化翻译器映射为候选残差，并用无标签的 Evidence Gate 按条件决定语义修正的引入与否及幅度——即图神经网络 + 预训练语言模型嵌入 + 条件级门控路由的混合范式。
- **主要发现与证据**：在六个基准数据集上，GSR 取得最高的三种子平均 20-DE 相关性，相对最强非 GSR 基线最高提升 67.5%；分析进一步表明可靠性随条件变化，无条件引入语义信息会损害预测。
- **可借鉴点（研究建议）**：（推测性建议，非论文已证明结论）其「零初始化残差 + 无标签门控」的融合策略可借鉴：在序列到增强子活性模型中引入预训练基因组基础模型嵌入时，可让预训练知识仅在证据充分时进入，避免 padding 等伪影无条件污染预测。
- **迁移边界**：原任务是基于基因图的单细胞扰动响应外推，与我的 DNA 序列到增强子活性的 sequence-to-function 任务在输入表示与模型结构上均不同；其「无条件使用预训练信息会退化」的结论仅在扰动预测语境下成立，Evidence Gate 能否迁移到序列模型、能否缓解 padding 伪影、以及是否跨细胞类型泛化，均未被证明。
- **阅读时核实**：Evidence Gate 的具体构造：它依赖什么无标签统计量（图拓扑置信度、语义-图一致性还是其他信号）来决定按条件引入语义残差，是否真正无监督、有无从训练条件隐性泄漏监督，且在分布外条件上该门控是否校准？

[原文](https://arxiv.org/abs/2612.38866)

作者：Binrui Zhang, Chunchen Wang, Li Sun, Guangyu Wang, Philip S. Yu, Chuan Shi
机构：当前 API 未提供机构信息

### 英文摘要

Single-cell perturbation assays measure gene-expression responses to genetic interventions, but their condition space precludes exhaustive measurement. Prediction can therefore prioritize unmeasured conditions. Gene dependencies are naturally represented as graphs: coexpression and functional relations let graph models transfer observed effects, yet sparse training or graph support weakens extrapolation. Pretrained representations provide complementary knowledge, but may perturb reliable graph responses in the current context. Thus, for each unmeasured condition, the model must decide whether semantic information should correct the graph prediction and by how much without observing its response. We propose Graph-grounded Semantic Routing (GSR), a framework for single-cell perturbation prediction. GSR builds a topology-aware graph response, maps frozen text-derived semantics through a zero-initialized translator to a candidate perturbation-track residual, and uses a label-free Evidence Gate for bounded condition-wise admission. To our knowledge, GSR is the first perturbation-prediction framework to make graph-semantic reliability explicit, label-free, and auditable at the condition level. Across six benchmark datasets evaluated with Systema, GSR has the highest three-seed mean 20-DE correlation, with relative gains of up to 67.5% over the strongest non-GSR baseline. Analyses show that reliability varies by condition and that unconditional semantic admission can degrade prediction.

---

## 8. OmegaRNA: An RNA Language Model for MicroRNA Precursor Recognition Across Species and Families

bioRxiv · 预印本 · 2026-12-22 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：在RNAcentral上大规模预训练的核酸语言模型做序列到功能识别（miRNA前体），与DNA语言模型/生物序列表示学习兴趣直接契合，且强调对未见物种/家族的泛化
- **任务与验证范围**：输入：RNA序列窗口（pre-miRBench v4 的 31,328 个窗口）；输出：miRNA 前体（发夹）识别排序，预训练阶段输出掩码核苷酸及每个标注位置的配对状态。物种/体系：跨物种评估（含 8 个额外物种，具体物种清单摘要未说明）；无细胞类型体系。验证范围：21 个系统在匹配条件下对比，明确包含物种与家族均从训练中留出的跨家族/跨物种泛化验证。
- **核心方法**：在 RNAcentral 48.0M 条序列上预训练的 RNA 语言模型（BERT 式掩码建模范式），预训练目标为掩码核苷酸预测 + 逐位置配对状态预测的双任务，large 版本 142.4M 参数。
- **主要发现与证据**：OmegaRNA-large 是 21 个对比系统中唯一三项指标均排第一者：mAP 0.9658、位点召回 92.03%、家族召回 88.05%；较所有已发布预测器 mAP 至少高 0.047（置信区间不含零）；在物种与家族均未见训练的设定下仍领先（0.9150 vs 0.8818），8 个额外物种的全部 5 组匹配训练对中平均领先 0.0344；优势集中于小家族（排除单例后家族平均召回 84.01% vs 75.51%）。
- **可借鉴点（研究建议）**：其将“逐位置结构状态预测”纳入预训练目标的做法与我的虚拟表观遗传特征思路同构，且“按家族而非按位点汇总召回”的评估设计可启发我按细胞类型/元件类别而非按位点评估增强子活性预测——此为对迁移的推测性建议，非论文已证明的结论。
- **迁移边界**：原任务为 RNA 序列→miRNA 发夹结构识别，我的任务为 DNA 序列→增强子活性（细胞类型特异调控功能），存在序列模态与任务性质差异；其跨物种/跨家族泛化结论不能等同于跨细胞类型泛化；摘要完全未涉及 padding 对模型行为的影响，不能据此对 padding 问题作任何推断。
- **阅读时核实**：原文是否有消融实验证明“逐位置配对状态预测”这一结构监督目标（而非 48M 序列规模预训练本身）是跨家族泛化优势的来源——这直接关系到逐位置状态监督能否迁移到我的虚拟表观遗传特征设计。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.21.775736v1) · [DOI](https://doi.org/10.64898/2026.12.21.775736)

作者：Rahimi, A., Behnam, E., Talebniya, S., Bonrhgazy, P., Rezazadeh, F.
来源标注的末位/通讯作者：Farhad Rezazadeh
机构：Universitat Politecnica de Catalunya

### 英文摘要

A microRNA precursor screen of a newly sequenced genome returns far more candidate hairpins than any laboratory can test, so what matters is not how many annotated loci a predictor recovers but how many distinct microRNA families reach its shortlist. Benchmarks score recall over loci, which a system can inflate by recognising a few very large families. We present OmegaRNA, an RNA language model pretrained on 48.0 million RNAcentral sequences to predict both masked nucleotides and the pairing state of every labelled position, and compare 21 systems on the 31,328 windows of pre-miRBench v4 under matched conditions. OmegaRNA-large, with 142.4 million parameters, is the only system ranked first on all three reported measures, with mean average precision 0.9658, recall across loci 92.03% and recall across families 88.05%. It exceeds every released predictor by at least 0.047 in mean average precision, each interval excluding zero, and leads where both the species and the families are withheld from training (0.9150 against 0.8818). On eight further species it leads in all five matched training pairs, by 0.0344 on average (95% interval 0.0234 to 0.0454). Its advantage lies in smaller families; excluding singletons, mean family recall is 84.01% against 75.51%. OmegaRNA-large therefore gives the best overall performance of the systems compared, and its clearest advantage falls where a screen is hardest, on species and families that supervised training never saw.

---

## 9. What Does Domain Knowledge Add to a Small Protein Language Model?

arXiv · 预印本 · 2026-12-23 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统评估外部知识对蛋白质语言模型的增益来源与标签泄漏问题，与我评估基因组基础模型（如padding策略评测）的方法论关切高度呼应。
- **任务与验证范围**：输入：蛋白质序列 + 三类外部知识（GO图、UniProt序列特征、生物物理描述符）；输出：四个蛋白功能预测任务（膜/可溶定位、EC编号、蛋白丰度、二级结构）。物种/数据体系：摘要未说明（基于UniProt/GO的蛋白集）。验证范围：两个编码器（ESM-2 8M、k-mer编码器）×三知识源×四任务的受控消融；不涉及细胞类型维度，摘要未说明跨数据集泛化。
- **核心方法**：提出按知识来源三分的理论框架（序列可计算/独立证据/与标签同源），在小规模蛋白语言模型上通过受控知识注入、标签同源字段移除和知识-only基线检验各类知识的增益模式。
- **主要发现与证据**：对ESM-2，三种知识源在EC、丰度、二级结构上的增益均不超过随机种子间方差，GO对定位无帮助；UniProt特征使定位加权F1从92.5升至96.9（ESM-2）、从78.3升至98.8（k-mer编码器）；GO分支使k-mer编码器EC任务AUPRC提升3.6倍但仍低于ESM-2；移除与标签同源的亚细胞定位字段后ESM-2降至91.8（低于纯序列），k-mer编码器降至87.7（仍高9.4点）；单条UniProt注释的未训练规则达91.3%准确率（纯序列92.5%）。结论：知识增益取决于来源与编码器已能从序列计算的内容。
- **可借鉴点（研究建议）**：其知识来源三分法、标签同源字段消融和知识-only基线可直接迁移到我评估虚拟表观遗传特征的设定：需辨明虚拟特征是序列可推导、独立证据、还是与增强子活性标签同源（如源自同一细胞类型表观基因组数据），并先跑特征-only基线——这是对我研究的推测性建议，论文未在DNA/增强子任务上验证此框架。
- **迁移边界**：原论文为蛋白序列+人工注释知识→蛋白功能，与我的DNA序列→跨细胞类型增强子活性任务在模态和任务上均不同；其核心结论（强编码器可自行从序列计算知识、增益取决于来源）在基因组学预训练模型与虚拟表观遗传特征上未经验证，只能作为评估方法论借鉴；论文完全不涉及padding，也不涉及跨细胞类型泛化，不能将结论外推到我的设定。
- **阅读时核实**：论文以'增益不超过随机种子间方差'作为核心否定性判据，需核实该种子方差如何估计（几个种子、是否同一数据划分、方差度量方式），这既决定其否定性结论的统计稳健性，也直接决定我评估padding效应时应设定的噪声阈值。

[原文](https://arxiv.org/abs/2612.39698)

作者：Ramayanam Naga Achyuth, Hitaeshi Sehgal, Tirtharaj Dash, Nilanjana Maji
机构：当前 API 未提供机构信息

### 英文摘要

Protein language models (pLMs) learn from sequences alone, while much of what is known about proteins is held in curated resources such as the Gene Ontology (GO) and UniProt. Adding such knowledge is common; what it adds is often unclear. We give a formal account that separates knowledge computed from the sequence, knowledge from independent evidence and knowledge that shares its source with the labels, and that predicts a different pattern of gains for each. We tested these patterns on ESM-2 (8M parameters) and a k-mer encoder, with three knowledge sources (a GO graph, UniProt sequence features and biophysical descriptors) and four tasks (membrane versus soluble localisation, enzyme commission (EC) numbers, protein abundance and secondary structure). With ESM-2, no source gave a gain larger than the variation between random seeds on EC numbers, abundance or secondary structure, and GO did not help localisation. On EC numbers the same GO branch multiplied the k-mer encoder's area under the precision-recall curve by 3.6, yet left it far below ESM-2. On localisation, UniProt features raised the weighted F1 score from 92.5 to 96.9 with ESM-2 and from 78.3 to 98.8 with the k-mer encoder. Removing the curated subcellular location, the field the labels were derived from, and keeping every other input took ESM-2 to 91.8, below the sequence-only model, and the k-mer encoder to 87.7, still 9.4 points above sequence alone, a gain from inputs we did not remove one at a time. An untrained rule on one UniProt annotation reached 91.3% accuracy, against 92.5% for sequence alone. What knowledge adds therefore depends on its provenance and on what the encoder can already compute. We recommend knowledge-only baselines, removal of label-derived fields and a statement of provenance for every input.

---

## 10. A peptide foundation model transfers across the MHC class I pathway and improves neoantigen prioritization

bioRxiv · 预印本 · 2026-12-22 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：肽段基础模型自监督预训练并跨MHC通路六个任务迁移，是生物序列表征学习与基础模型范式的直接案例。
- **任务与验证范围**：输入：8-14残基肽段序列（预训练语料为2.33亿条人类及以外源病毒为主的肽段）；输出：MHC I抗原呈递与T细胞识别通路六个任务的预测（蛋白酶体切割、TAP转运、pMHC结合、pMHC稳定性、抗原呈递、免疫原性）及新抗原排序。体系：人类肿瘤新抗原/个性化疫苗场景。验证范围：13个基准数据集 + 96名癌症患者队列（跨患者、无患者特异性训练）；不涉及细胞类型层面验证，摘要未说明预训练目标函数与模型架构细节。
- **核心方法**：在大规模短肽序列上自监督预训练的肽段基础模型（iPepFound），以共享表征迁移至通路级多个下游任务；其中免疫原性预测器iPepFoundIMM用三角乘法更新建模pMHC残基三元组相互作用。
- **主要发现与证据**：在13个基准上，迁移后的预测器达到或超过各领域专用模型；在96名患者中，无需患者特异性训练的新抗原排序比NetMHCpan-4.0使多20%的患者至少有一个已验证新抗原进入top-20；KRAS G12D等复发驱动突变肽在携带该突变患者中位列前三候选。
- **可借鉴点（研究建议）**：对我是推测而非论文结论：其“短序列大规模自监督预训练 + 统一表征多任务迁移 + 无个体化训练直接排序”的范式，可启发我评估预训练基因组学模型在跨细胞类型增强子活性预测中的零样本/少样本迁移设计，但该迁移未被论文证明。
- **迁移边界**：原任务为氨基酸短肽（8-14残基）→免疫呈递与免疫原性，与我的DNA调控序列→跨细胞类型增强子活性任务在字母表、序列长度尺度与生物学机制上均不同；其跨任务与跨患者泛化不能等同于跨细胞类型或跨序列模态泛化。摘要未涉及padding处理，且肽段长度范围极窄（仅7种长度），其长度处理经验不能直接外推到长且变长的DNA序列。
- **阅读时核实**：iPepFound如何处理8-14残基的变长输入：是否使用padding、长度信息如何编码、padding或长度偏置是否影响预训练表征及下游迁移性能？这直接关系到我关注的预训练模型padding影响问题。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.21.775894v1) · [DOI](https://doi.org/10.64898/2026.12.21.775894)

作者：Ma, M., Ding, J.
来源标注的末位/通讯作者：Jiarui Ding
机构：University of British Columbia

### 英文摘要

Identifying tumor-derived peptides that activate CD8+ T cells is a bottleneck for personalized cancer vaccine development. Computational approaches treat crucial steps from antigen processing to T cell recognition largely as separate tasks, each addressed by task-specific algorithms, with limited sharing of learned representations that can be utilized to address these tasks jointly. Here, we introduce iPepFound, a peptide foundation model pretrained on 233 million human and foreign (mostly viral) 8-14-residue peptides in a self-supervised manner. We transfer iPepFound to six prediction tasks along the MHC class I antigen presentation and T cell recognition pathway: proteasomal cleavage, transport by the transporter associated with antigen processing (TAP), peptide-MHC (pMHC) binding, pMHC stability, antigen presentation, and immunogenicity. Our immunogenicity predictor, iPepFoundIMM, learns relationships among pMHC residue triads through triangular multiplicative updates. Across 13 benchmarks, the transferred predictors match or outperform domain-specific models. Across 96 cancer patients, ranking neoantigens without patient-specific training places at least one validated neoantigen in the top-20 shortlist for 20% more patients than NetMHCpan-4.0, an established antigen presentation predictor whose scores were deposited with the cohort. Recurrent cancer driver mutations such as KRAS G12D rank among the top three candidates in patients carrying these mutations.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-22 00:00, 2026-12-25 00:00) UTC；抓取 arxiv 66/biorxiv 120/pubmed 62 → 粗筛 48 篇 → LLM 选中 10 篇；arXiv 独立窗口 [2026-12-22 00:00, 2026-12-25 00:00) UTC
