# Paper Scout 日报 2026-11-29

共推荐 **2** 篇论文。

## 1. Deep Learning-Guided Design of Candidate Synthetic Cis-Regulatory Elements for a TCF7+ Progenitor-Exhausted-like CD8+ T-Cell State

bioRxiv · 预印本 · 2026-11-27 · 相关性 9/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接使用CREsted框架微调Borzoi模型进行细胞类型特异性CRE设计，与用户的增强子设计及增强子活性预测研究高度吻合。
- **任务与验证范围**：输入：DNA序列 → 输出：多细胞群体染色质可及性预测及合成CRE设计；物种/体系：小鼠感染和肿瘤模型的CD8+ T细胞耗竭状态；验证范围：跨11个T细胞亚群进行计算预测比较，功能验证摘要未说明
- **核心方法**：基于CREsted框架微调预训练Borzoi模型进行序列到染色质可及性预测，并利用模型进行序列优化生成合成CRE。
- **主要发现与证据**：微调模型在留出染色体上识别C1选择性区域的平均精度为0.242（约10倍于随机基线）；通过序列优化生成了196个1,000-bp的合成CRE，在8种DNA背景下预测可及性较最强竞争群体高至少2倍。
- **可借鉴点（研究建议）**：可借鉴其利用预训练基因组学模型微调以预测细胞类型特异性CRE活性，并基于模型归因进行序列设计的范式。
- **迁移边界**：原论文聚焦小鼠T细胞亚群的染色质可及性预测与序列生成，未涉及预训练模型padding策略的评估；其跨细胞类型泛化仅限于T细胞内部状态，不能直接等同于跨谱系增强子活性预测或padding影响的结论。
- **阅读时核实**：预训练Borzoi模型在微调和预测阶段如何处理输入序列的长度差异或padding，这是否会影响C1选择性区域的预测精度？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.23.768730v1) · [DOI](https://doi.org/10.64898/2026.11.23.768730)

作者：Buhn, N., Lee, M., Kim, D., Gill, S.
来源标注的末位/通讯作者：Nasreen Buhn
机构：University of Pennsylvania

### 英文摘要

Progenitor-exhausted CD8+ T cells (Tex-prog) are essential for sustaining T-cell-mediated immunity during chronic infection and cancer and therefore offer a promising immunotherapy target. Synthetic cis-regulatory elements (CREs) could enable selective transgene expression in Tex-prog cells, but whether they can distinguish this population from closely related CD8+ T-cell exhaustion states remains unclear. Here, we integrated publicly available paired single-cell ATAC-seq and single-cell RNA-seq datasets from mouse infection and tumor models and identified an ATAC-defined Tex-prog-like population (C1). We used the CREsted framework to fine-tune a pretrained Borzoi model to predict chromatin accessibility across C1 and ten comparator populations. We then used CREsted to design candidate synthetic CREs with predicted preferential accessibility in C1. The fine-tuned model achieved an average precision of 0.242 for identifying C1-selective regions on chromosomes held out from fine-tuning, approximately tenfold higher than the random-ranking baseline. Sequence optimization generated 196 1,000-bp designs with at least twofold higher predicted accessibility in C1 relative to the strongest competing population across eight DNA backgrounds. Motif enrichment and sequence-attribution analyses identified sequence patterns associated with AP-1, NFAT, POU, EGR, and TCF/LEF transcription factor families. Together, these findings identify candidate synthetic CREs with predicted preferential accessibility in a Tex-prog-like CD8+ T-cell population and provide a foundation for future experimental evaluation of their functional enhancer activity and cell-state specificity.

---

## 2. Unifying Gene Regulatory Network Inference and Sequence-to-Expression Modeling via Bilinear Sparse Regression for De Novo TF-DNA Interaction Discovery

bioRxiv · 预印本 · 2026-11-28 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：统一GRN推断与sequence-to-expression建模，直接涉及用户核心研究兴趣中的sequence-to-function问题。
- **任务与验证范围**：输入：转录组数据（TF丰度）与启动子k-mers序列 → 输出：基因表达预测与从头发现的TF特异性结合motif（TFBM）；研究物种/细胞体系：摘要未说明；验证范围：摘要未说明是否跨细胞类型，提及与实验验证的TFBM进行匹配验证
- **核心方法**：采用双线性稀疏回归构建凸优化框架，将基因表达建模为启动子k-mers与TF丰度交互的函数。
- **主要发现与证据**：BRIDGE无需先验motif库即可从头重建高保真TFBM，且与实验验证结果匹配；其凸优化目标保证了全局最优解。
- **可借鉴点（研究建议）**：将序列特征与反式因子丰度进行显式双线性建模的思路，或许可为探索增强子序列与表观调控因子活性的交互机制提供参考。
- **迁移边界**：原论文聚焦于启动子序列与TF丰度对基因表达的联合建模，未涉及游离型增强子活性预测、虚拟表观遗传特征或预训练模型的padding策略，直接迁移至我的任务需重新设计特征空间与模型架构。
- **阅读时核实**：BRIDGE在处理高维k-mers特征与多TF组合时，双线性稀疏回归的凸优化求解具体依赖何种正则化策略以保证计算效率与稀疏性？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.26.769492v1) · [DOI](https://doi.org/10.64898/2026.11.26.769492)

作者：Alonso Esteve, J., de Ridder, D., van Dijk, A.-J.
来源标注的末位/通讯作者：Jordi Alonso Esteve
机构：University of Amsterdam

### 英文摘要

Inferring transcription factor (TF)-DNA interactions from transcriptomic data is key to deciphering the genomic regulatory code. Existing computational approaches generally focus either on identifying trans-regulatory dynamics via gene regulatory network (GRN) inference or cis-regulatory sequence logic via sequence-to-expression (S2E) modeling. This requires fitting separate models across individual genes or conditions, which obscures shared regulatory structures and fails to explicitly capture cis-trans interactions.Here, we introduce BRIDGE (Bilinear Regulatory Inference from DNA and Gene Expression), a computationally efficient framework that unifies GRN inference and S2E modeling into a single, convex optimization objective. By explicitly modeling gene expression as a function of the interaction between promoter k-mers and TF abundances, BRIDGE guarantees a unique global minimimum while enabling de novo discovery of TF-specific binding motifs (TFBMs). Without the use of prior motif libraries, BRIDGE reconstructs high-fidelity TFBMs matching experimentally validated ones. Hence, we establish a new conceptual framework for linking TF abundance to cis-regulatory sequence, providing a foundation for future approaches to build upon.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-11-26 00:00, 2026-11-29 00:00) UTC；抓取 biorxiv 161/pubmed 33 → 粗筛 21 篇 → LLM 选中 2 篇
