# Paper Scout 日报 2026-12-02

共推荐 **3** 篇论文。

## 1. What Do Biological Foundation Models Compute? Sparse Autoencoders from Feature Recovery to Mechanistic Interpretability

bioRxiv · 预印本 · 2026-12-01 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：综述使用稀疏自编码器解析生物基础模型（含DNA语言模型）的内部特征，直接涉及基因组基础模型的可解释性与调控元件特征
- **任务与验证范围**：输入：生物基础模型（蛋白质、DNA序列等）的激活值 → 输出：稀疏特征及生物学可解释性评估框架；研究物种/细胞体系：摘要未说明；验证范围：涵盖蛋白质、基因组语言模型、病理视觉Transformer、单细胞基础模型和蛋白质结构生成器，摘要未说明是否跨细胞类型。
- **核心方法**：稀疏自编码器（SAE）/稀疏字典学习，将模型激活分解为可解释的稀疏特征并进行机制可解释性评估。
- **主要发现与证据**：综述指出SAE能从模型激活中恢复与蛋白质二级结构、功能域及转录因子结合位点等相关的特征；提出了通过注释匹配、干预和独立实验数据比较评估特征的三维框架，并强调随机基线、可重复性检查和前瞻性实验是连接特征恢复与生物学理解的优先方向。
- **可借鉴点（研究建议）**：可借鉴SAE的特征恢复与干预评估框架，推测其可用于分析预训练基因组学模型中padding或虚拟表观遗传特征对增强子活性预测的机制性影响。
- **迁移边界**：原论文为跨生物基础模型的可解释性方法综述，我的研究聚焦于特定DNA序列的增强子活性预测及padding影响；SAE在跨细胞类型或特定序列功能（如游离型增强子）上的泛化能力未被该综述证明，直接迁移需谨慎。
- **阅读时核实**：原文在讨论基因组调控元件的特征恢复时，是否具体说明了如何避免“注释与训练序列同源”导致的评估循环性？

[原文](https://www.biorxiv.org/content/10.64898/2026.03.04.709491v1) · [DOI](https://doi.org/10.64898/2026.03.04.709491)

作者：Makus, Y. V., Orlov, A. V., Ashniev, G. A., Nikitin, P. I., Orlova, N. N.
来源标注的末位/通讯作者：Alexey V Orlov
机构：GPI RAS

### 英文摘要

Foundation models trained on protein and DNA sequences are increasingly used to interpret variants, design drugs, and predict gene regulation. Existing methods can reveal what biological information these models encode, leaving open how that information shapes their predictions. Sparse autoencoders decompose model activations into features, with only a small subset active for a given input. Some of these features align with recognizable biological concepts. We review studies of sparse dictionary learning published or posted from 2024 to 2026. They cover protein and genomic language models, pathology vision transformers, single-cell foundation models, and protein structure generators. Studies using different architectures and evaluation methods have recovered features associated with protein secondary structure, functional domains, and genomic regulatory elements such as transcription factor binding sites. Matching features to annotations can introduce circularity when the annotations and training sequences come from the same resources. We assess three aspects of the evidence for SAE features. Annotation matching measures their association with known biological properties. Interventions test whether changing a feature's activation affects the model's predictions. Comparisons with independent experimental data test whether predictions based on a feature agree with measured biological effects. We identify randomized baselines, reproducibility checks, and prospective experiments as priorities for connecting feature recovery to biological understanding. This framework clarifies when a recovered feature can help explain a model's predictions and when it can guide an experiment in biology.

---

## 2. RNA profile selection and reuse in pseudo-multiome construction influence downstream gene regulatory network inference

bioRxiv · 预印本 · 2026-12-01 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：评估单细胞RNA-ATAC配对策略对增强子调控网络推断的影响，直接涉及增强子调控网络和计算方法评估。
- **任务与验证范围**：输入：scRNA-seq 与 scATAC-seq 数据的伪多组学配对 → 输出：增强子相关基因调控网络及候选复发相关 eRegulons；研究物种：摘要未说明（推测为人类）；细胞体系：儿童急性髓系白血病（AML）外周血和骨髓细胞，及成人 AML 验证队列；验证范围：跨诊断与复发时间点，并跨成人 AML 患者验证候选 eRegulons 表达变化。
- **核心方法**：基于不同 RNA-ATAC 配对策略构建伪多组学数据，利用 SCENIC+ 框架推断基因调控网络，并通过基准测试系统量化配对选择与 RNA 重复使用对网络一致性的影响。
- **主要发现与证据**：不同配对策略导致下游推断网络显著分歧（共享 eRegulons 中位活性相关性 0.72-0.81，但目标基因 Jaccard 指数仅 0.07-0.10）；基于推断的配对虽比随机配对恢复更多原生配对（982 vs 209），但在网络指标上一致性更低；细胞匹配准确性不能预测下游 GRN 一致性。
- **可借鉴点（研究建议）**：该研究对输入构建方式敏感性的系统量化思路，可启发我在评估预训练模型 padding 影响时，不仅关注预测精度，还应考察不同 padding 策略对下游增强子活性预测结果一致性和特征方差保留的影响。
- **迁移边界**：原论文任务为单细胞多组学配对构建对 GRN 推断的影响，我的任务为 DNA 序列到增强子活性的预测及 padding 评估。两者数据模态（单细胞多组学 vs DNA 序列）和核心目标（GRN 推断 vs 增强子活性预测）不同，原论文关于配对和重复使用的具体结论不可直接迁移至序列模型的 padding 评估。
- **阅读时核实**：原文在比较不同配对策略时，如何控制 SCENIC+ 本身随机性或其他超参数对网络差异的影响？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.24.768982v1) · [DOI](https://doi.org/10.64898/2026.11.24.768982)

作者：Zheng, C., Zhai, T., Wang, Z., Shen, L.
来源标注的末位/通讯作者：Li Shen
机构：University of Pennsylvania

### 英文摘要

Computational integration of separately measured single-cell RNA sequencing (scRNA-seq) and chromatin accessibility (scATAC-seq) enables enhancer-linked gene regulatory network (GRN) inference, but the effects of RNA-ATAC partner selection and repeated RNA profile assignments on downstream networks remain incompletely characterized. In this study, we applied two previously published pairing constructions to a longitudinal pediatric acute myeloid leukemia cohort as inputs to SCENIC+ and found that they produced substantially divergent inferred networks: shared eRegulons exhibited median cell-type activity correlations of 0.72 to 0.81, whereas median target-gene Jaccard indices ranged from 0.07 to 0.10 across diagnosis and relapse samples. To separately quantify the effects of RNA partner selection and RNA reuse on the downstream network, we benchmarked pairing constructions against native-pairing SCENIC+ networks in peripheral blood and bone marrow datasets, with reuse multiplicities matched in the bone marrow comparison. In the bone marrow benchmark, inference-based pairing recovered more native RNA-ATAC partners than random pairing (982 versus 209 of 69,249 cells at reuse 2.008) but showed lower agreement across all seven network metrics. Across increasing reuse levels, the relative advantage of inference-based pairing reversed, accompanied by lower retention of within-cell-type AUCell variance than reuse-matched random pairing (94.9% versus 99.9% at reuse 2.008). A low-reuse random pairing approach was subsequently applied to the longitudinal leukemia cohort, substantially altering the inferred networks and yielding 55 candidate relapse-associated eRegulons, whose expression-score changes showed directional agreement in 59 paired adult AML patients. Our study demonstrates that cell-matching accuracy and cell-type activity correlation do not necessarily predict downstream GRN agreement, highlighting the importance of evaluating RNA reuse and input-construction sensitivity in multimodal regulatory inference.

---

## 3. COMET: Inferring Cell-State Transitions and Gene Regulatory Networks from Unpaired Single-Cell Multiomics

bioRxiv · 预印本 · 2026-12-01 · 相关性 6/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：整合单细胞RNA和ATAC数据推断基因调控网络和细胞状态转换，与调控基因组学和单细胞扰动相关。
- **任务与验证范围**：输入：未配对的scRNA-seq与scATAC-seq数据 → 输出：有向细胞状态转换轨迹与细胞特异性基因调控网络；研究物种/细胞体系：摘要未说明；验证范围：跨多种生物过程验证，未明确是否跨特定细胞类型。
- **核心方法**：结合基于图的细胞状态进展估计与染色质可及性起点选择，通过掩蔽基因表达重建目标学习基序约束的稀疏细胞特异性GRN。
- **主要发现与证据**：COMET能在未配对多组学数据中恢复具生物学意义的有向轨迹，并表征随细胞连续变化的调控程序及不同细胞命运相关的调控因子（摘要未提供具体性能数字或基线对比）。
- **可借鉴点（研究建议）**：其利用染色质可及性与基因表达残差作为局部方向信号（基于chromatin priming）的思路，可能对探索虚拟表观遗传特征与转录调控关系有参考价值，此为推测。
- **迁移边界**：原论文聚焦未配对单细胞多组学的轨迹与GRN推断，与我的DNA序列到增强子活性的预测及padding影响评估在数据模态（多组学 vs 序列）和任务目标上差异显著，无法直接迁移其轨迹推断或GRN构建方法。
- **阅读时核实**：COMET在计算“可及性-表达残差”以提供局部方向信号时，具体采用了何种数学定义和计算方式？该残差是否对噪声或批次效应敏感？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.30.770306v1) · [DOI](https://doi.org/10.64898/2026.11.30.770306)

作者：Chatterjee, S., Canter, E., Shi, L., Zhang, M., Zweig, A., Myers, J. D., Dumitrascu, B., Azizi, E.
来源标注的末位/通讯作者：Elham Azizi
机构：Columbia University

### 英文摘要

Cell state transitions underlie fundamental biological processes like cellular differentiation, development, and disease, yet inferring their direction and associated regulatory programs from single-cell snapshots remains a major challenge. Most trajectory inference methods require prior biological knowledge to orient inferred trajectories. Splicing-based RNA velocity provides directional information but depends on reliable quantification of spliced and unspliced transcripts and assumptions about RNA kinetics. Integrating chromatin accessibility with gene expression provides complementary regulatory information, but connecting directed trajectories with continuously varying gene regulatory networks (GRNs) remains challenging, especially when modalities are measured in different cells. Here, we present COMET, a framework that integrates unpaired single-cell RNA sequencing (scRNA-seq) and single-cell ATAC sequencing (scATAC-seq) data to infer directed cell-state transitions and cell-specific GRNs. COMET orients trajectories using graph-based estimates of cell-state progression, with an origin selected based on chromatin-accessibility patterns. Where these estimates provide weak directional information, accessibility-expression residuals provide an additional local directional signal motivated by chromatin priming. In parallel, COMET learns motif-constrained, sparse cell-specific GRNs through a masked gene expression reconstruction objective, allowing inferred regulatory programs to vary continuously across cells and resolving the regulators associated with distinct cellular fates. These inferred GRNs also provide a regulatory-informed tilt to the trajectory, refining the direction of cell-state progression. Across diverse biological processes, COMET recovers biologically meaningful trajectories while characterizing regulatory programs associated with various cellular fates, providing an interpretable framework for connecting chromatin dynamics, gene regulation, and cell-state transitions from unpaired data.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-11-29 00:00, 2026-12-02 00:00) UTC；抓取 biorxiv 160/pubmed 315 → 粗筛 100 篇 → LLM 选中 3 篇
