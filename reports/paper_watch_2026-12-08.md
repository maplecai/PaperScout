# Paper Scout 日报 2026-12-08

共推荐 **4** 篇论文。

## 1. NucEngram: Conditional n-gram Memory for DNA Language Models

arXiv · 预印本 · 2026-12-05 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：提出了一种带有条件n-gram记忆的DNA语言模型，直接与我的基因组基础模型和DNA语言模型研究高度相关。
- **任务与验证范围**：输入：DNA序列 → 输出：下游基因组学任务预测；物种/细胞体系：摘要未说明；验证范围：18个Nucleotide Transformer任务及三个基准测试套件，未明确提及跨细胞类型验证
- **核心方法**：结合冻结哈希映射与门控机制的条件n-gram记忆模块，将其集成至双向DNA编码器的浅层网络中。
- **主要发现与证据**：在仅使用0.5-10%训练数据微调时，NucEngram相比无记忆骨干网络在18个NT任务上平均MCC提升8-15%，以约2%的算力代价实现参数量翻倍，并在GUE等基准上与2.5B参数模型表现相当。
- **可借鉴点（研究建议）**：可推测在增强子活性预测中，引入显式记忆表缓存高频转录因子motif或虚拟表观特征，可能提升少样本下的模型泛化能力。
- **迁移边界**：原论文验证于通用DNA语言模型基准，未直接证明其在特定细胞类型增强子活性预测或padding序列处理上的有效性；记忆机制对padding token的响应行为及跨细胞类型泛化需重新评估。
- **阅读时核实**：条件n-gram记忆模块在处理包含padding的定长序列输入时，是否会因哈希碰撞或提取到无关模式而影响预测稳定性？

[原文](https://arxiv.org/abs/2612.08990)

作者：Ke Ding, Brian Parker, Jiayu Wen
机构：当前 API 未提供机构信息

### 英文摘要

Genomic language models add capacity by adding dense computation at every nucleotide, yet much of what they must learn, such as transcription-factor motifs, splice signals and CpG-associated patterns, consists of short sequences that recur throughout the genome and can be looked up rather than recomputed. We introduce NucEngram, to our knowledge the first bidirectional DNA encoder with conditional n-gram memory: overlapping n-grams are mapped by frozen hashes to learned lookup tables, and the retrieved rows are gated into shallow layers. We test it systematically against no-memory backbones pretrained on the same corpus, objective and length curriculum at four model sizes. The memory more than doubles the encoder's parameters while adding about 2% to its arithmetic per token. With limited labelled data, fine-tuned on 0.5-10% of the training set on most of the 18 Nucleotide Transformer tasks, NucEngram raises mean MCC by 8-15% over the no-memory backbone, and with half the labels it still exceeds that backbone. Under the published protocols, NucEngram performs competitively with larger models across three benchmark suites, including NT-v2 500M on the Nucleotide Transformer benchmark and the 2.5B-parameter Nucleotide Transformer on GUE. Ablations show that the memory sharply reduces the model's reliance on its first backbone layer and that accuracy depends on what the tables learn in pretraining. Explicit sequence memory is thus an inexpensive way to add capacity to genomic language models.

---

## 2. EpiFold predicts chromatin organization across genomic scales and biological settings

bioRxiv · 预印本 · 2026-12-07 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：从DNA序列和表观基因组特征预测3D染色质组织，属于sequence-to-function和调控基因组学范畴。
- **任务与验证范围**：输入：DNA序列单独或结合基因组和表观遗传特征（如ChIP-seq） → 输出：顺式和反式染色质接触图（Hi-C, Micro-C, HiChIP, ChIA-PET）；研究物种：摘要未说明；细胞体系：摘要未说明具体细胞系，但验证范围跨多种细胞类型
- **核心方法**：EpiFold，基于深度学习的序列到染色质接触图预测框架，支持多模态输入融合
- **主要发现与证据**：在匹配基准下，EpiFold跨多种细胞类型预测Hi-C和Micro-C图谱优于现有模型，且更长基因组上下文和额外表观遗传输入能进一步提升性能；提供对应ChIP-seq特征时，可准确预测H3K27ac等组蛋白修饰的HiChIP和ChIA-PET接触图
- **可借鉴点（研究建议）**：可借鉴其量化表观遗传输入对序列基线模型性能提升的评估方式，用于验证虚拟表观遗传特征在增强子活性预测中的增益
- **迁移边界**：原论文预测3D染色质接触图，我的任务预测增强子活性和处理预训练模型padding；其表观特征融合策略及跨细胞类型泛化效果不能直接等同于在我的任务上的表现，需注意任务目标差异
- **阅读时核实**：EpiFold在处理DNA序列输入时，对基因组上下文长度的设定及截断/padding策略是什么？更长上下文带来的性能提升是否在特定长度后达到饱和？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.04.770559v1) · [DOI](https://doi.org/10.64898/2026.12.04.770559)

作者：Yu, S., Wong, J. H.-y., Zhao, H., Yue, F.
来源标注的末位/通讯作者：Feng Yue
机构：Northwestern University

### 英文摘要

Recent advances in deep learning have made it possible to predict three-dimensional (3D) genome organization from DNA sequence. However, it remains unclear how accurately DNA sequence alone can predict contacts associated with active or repressive histone modifications and how much matched epigenomic data improve these predictions. Here we present EpiFold, a deep learning framework that predicts cis and trans chromatin contact maps from DNA sequence alone or together with genomic and epigenomic profiles. EpiFold outperforms existing models in predicting Hi-C and Micro-C maps across multiple cell types under matched benchmark conditions, with further gains from longer genomic contexts and additional epigenomic inputs. We show that EpiFold can also accurately predict HiChIP and ChIA-PET contact maps for different histone modifications (such as H3K27ac and H3K27me3) and proteins when the corresponding ChIP-seq profiles are provided, and we quantify how much each profile improves prediction over sequence-only models. Finally, EpiFold predicts changes in chromatin contacts associated with structural variants and patient-specific copy-number alterations. Together, these results establish EpiFold as a framework for predicting chromatin interactions and assessing how changes in chromatin state and genome sequence are reflected in 3D genome organization.

---

## 3. Predicting Transcriptional Responses to Diverse Perturbations with CellGemma

bioRxiv · 预印本 · 2026-12-07 · 相关性 7/10

- **为什么值得看**：CellGemma是预测单细胞扰动转录响应的基础模型，与你的'single-cell perturbation'和'virtual cell'研究兴趣直接相关。
- **中文笔记**：生成未成功，请参考下方原始摘要。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.02.770332v1) · [DOI](https://doi.org/10.64898/2026.12.02.770332)

作者：Wang, E., Mahmoudieh, P., Zhou, W. et al. (26 authors)
来源标注的末位/通讯作者：Shekoofeh Azizi
机构：Google DeepMind

### 英文摘要

Predicting how cells respond to genetic, chemical, and immunological interventions is central to elucidating cellular biology and guiding therapeutic development. This remains a major challenge for biological foundation models, with many approaches failing to outperform empirical baselines such as cell population-level mean responses. Here, we introduce CellGemma, an autoregressive language model for predicting transcriptional responses across small-molecule, genetic, cytokine, and clinical perturbations. CellGemma learns from more than 564 million single-cell profiles represented as 500 billion tokens and is fine-tuned on 10 datasets spanning 15,905 perturbations across 235 cell lines and 20 tissue lineages. By modeling residual deviations from population-average responses and representing genes as dedicated tokens, CellGemma focuses learning on context-specific variation beyond the shared response. Against eight competing methods across 32 held-out settings, it recovers 49% of the achievable biological signal on differential expression correlation, compared with 33% for a population-mean baseline and 31% for the best broad-coverage published model, making CellGemma the only broad-coverage method to surpass the population-mean baseline. Beyond benchmarking, we asked whether model-guided perturbations could increase cancer-cell antigen expression, sensitizing tumor cells to CAR T cells. In GPNMB-low or -negative thyroid carcinoma models, we performed virtual genome-wide gene knockdown and 15,000-compound screens to prioritize candidate modulators of GPNMB, a tumor-associated antigen. Prospective testing of perturbations absent from the training and evaluation data identified compounds that increased surface GPNMB expression and enhanced GPNMB CAR T cell killing, with effects varying across cell lines. These findings provide proof of concept for using foundation models to conduct virtual perturbation screens and prioritize experimentally testable hypotheses in cancer biology.

---

## 4. Learning Perturbation Effects Through Contrastive Alignment of Multimodal Biological Embeddings.

Bioinformatics (Oxford, England) · 期刊文献 · 2026-12-07 · 相关性 6/10

- **为什么值得看**：提出了一种多模态对比学习框架来对齐单细胞扰动特征与文本/图像嵌入，与我的单细胞扰动研究兴趣相关。
- **中文笔记**：生成未成功，请参考下方原始摘要。

[原文](https://pubmed.ncbi.nlm.nih.gov/43146796/) · [DOI](https://doi.org/10.1093/bioinformatics/btag915)

摘要提供的链接（未核验可用性）：[资源 1](https://github.com/VivLon/PertOmni_codes) · [资源 2](https://doi.org/10.5281/zenodo.23896407)

作者：Wenxin Long, Tianyu Liu, Artur Szałata, Fabian J Theis, Lingzhou Xue, Hongyu Zhao
来源标注的末位/通讯作者：Hongyu Zhao
机构：Department of Biostatistics, Yale University, New Haven, 06511, CT, USA

### 英文摘要

MOTIVATION: Multimodal single-cell perturbation screens offer a scalable approach for characterizing the effects of genetic and chemical interventions on cellular state. However, most existing representation-learning methods are tailored to a single perturbation modality and fail to explicitly incorporate external semantic knowledge, which limits their ability to generalize across datasets and perturbation types. RESULTS: We introduce PertOmni, a CLIP-style multimodal representation-learning framework that aligns transcriptomic perturbation signatures with text-derived embeddings of curated genes and compound descriptions, as well as image-derived embeddings from Cell Painting images. PertOmni jointly trains a shared transcriptomic encoder and dataset-specific text encoders using a masked contrastive objective that emphasizes within-cell-line discrimination while mitigating confounding effects arising from cell line heterogeneity. We evaluate the produced joint embedding space on bi-directional retrieval, drug-gene interaction inference, and perturbation prediction across both small-molecule and CRISPRi perturbation datasets, and demonstrate consistent improvements over strong baseline methods. AVAILABILITY AND IMPLEMENTATION: Source code is available at https://github.com/VivLon/PertOmni_codes and archived on Zenodo at https://doi.org/10.5281/zenodo.23896407. SUPPLEMENTARY INFORMATION: Supplementary data are available as a separate file.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-05 00:00, 2026-12-08 00:00) UTC；抓取 arxiv 113/biorxiv 102/pubmed 32 → 粗筛 41 篇 → LLM 选中 4 篇；arXiv 独立窗口 [2026-12-01 00:00, 2026-12-08 00:00) UTC
