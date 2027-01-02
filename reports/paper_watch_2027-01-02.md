# Paper Scout 日报 2027-01-02

共推荐 **5** 篇论文。

## 1. Metacell pretraining accelerates and improves representation learning from single-cell transcriptomes

bioRxiv · 预印本 · 2027-01-01 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接契合单细胞表征学习与扰动响应建模，但不涉及 DNA 序列输入、增强子活性预测或填充策略。
- **任务与验证范围**：单细胞转录组 → 基因功能与扰动响应表征，以及单细胞类型和药物响应分类。物种及具体细胞体系摘要未说明。验证覆盖两类模型架构、模拟表达噪声和跨研究药物响应预测；是否在留出的细胞类型上验证泛化，摘要未说明。
- **核心方法**：MetacellFormer 将转录谱相似的单细胞聚合为元细胞，并以聚合后的表达谱替代单细胞表达谱进行预训练，比较了 T5 式 Transformer 和残差多层感知机两类架构。
- **主要发现与证据**：相较全量和等规模单细胞预训练，元细胞预训练改善了基因功能与扰动响应表征；功能扰动检索的平均精度均值较全量基线相对提高约 148%。单细胞类型与药物响应分类表现相当，模拟噪声下的稳健性和跨研究药物响应泛化有所改善；训练三轮较全量基线提速 60.8 倍，计入元细胞构建后整体提速 11.8 倍。
- **可借鉴点（研究建议）**：若虚拟表观遗传特征存在稀疏或噪声，可在固定输入规模下比较同类样本聚合与随机抽样，检验聚合是否有助于预测增强子活性；这是待验证的建议。
- **迁移边界**：原论文聚合的是单细胞表达谱，而非 DNA 序列；跨研究药物响应泛化不等同于游离型增强子活性预测的跨细胞类型泛化，结果也不能用于判断序列补齐（padding）的影响。
- **阅读时核实**：在与等规模单细胞基线比较时，是否匹配了两组的总训练步数，以区分聚合收益与训练预算差异？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.21.775772v1) · [DOI](https://doi.org/10.64898/2026.12.21.775772)

作者：Jung, Y., Choi, I., Sung, E., Hwang, J., Song, K., Lee, I.
来源标注的末位/通讯作者：Insuk Lee
机构：Yonsei University

### 英文摘要

The scale and sparsity of single-cell transcriptomes hinder efficient biological representation learning. We introduce MetacellFormer, pretrained on metacells that aggregate transcriptionally similar cells. Aggregation reduced sparsity, sharpened cell-type marker signals and increased co-occurrence of functionally related genes within input sequences. Metacell pretraining improved functional gene and perturbation-response representations over full-corpus and size-matched single-cell pretraining, increasing mean average precision for functional perturbation retrieval by approximately 148% relative to full-corpus pretraining. The benefits of metacell pretraining generalized across T5-style Transformer and residual multilayer perceptron architectures. MetacellFormer maintained comparable cell-type and drug-response classification on individual cells while improving robustness to simulated expression noise and cross-study drug-response generalization. Over three epochs, metacell pretraining achieved a 60.8-fold speedup over full-corpus single-cell pretraining and an 11.8-fold overall speedup including metacell construction. Reusing metacells could substantially accelerate iterative model development, enabling exploration of diverse model designs and training strategies under a fixed computational budget.

---

## 2. CytoMemOmics: A Memory-Augmented Virtual Cell Agent for Multi-Omics Cytokine Perturbation Response Prediction

arXiv · 预印本 · 2026-12-31 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：联合预测细胞因子扰动后的转录组、细胞表面蛋白组和分泌组响应，高度契合虚拟细胞与扰动响应建模方向。
- **任务与验证范围**：细胞因子扰动条件、细胞背景、信号通路先验及历史实验响应 → 转录组、细胞表面蛋白组和分泌组的扰动响应。验证覆盖七个数据集和三种模态；研究物种、具体细胞体系及是否在训练未见的细胞类型上验证，摘要未说明。
- **核心方法**：以多模态 Transformer 联合预测三种组学响应，通过机制记忆按细胞背景调整信号传播，通过实验记忆检索并聚合跨供体、跨扰动条件的历史响应，再依据实验反馈选择性修正预测。
- **主要发现与证据**：模型在覆盖三种模态的七个数据集上表现与基线相当或更优；在 Parse10M 上，响应变化量的 Pearson 相关系数为 0.862，高于所有参评基线。消融实验支持两类记忆模块具有互补贡献。
- **可借鉴点（研究建议）**：可借鉴双记忆的消融设计，在我的增强子活性预测任务中分别评估调控先验和历史实验观测对虚拟表观遗传特征的增量价值；这是待验证的建议，并非论文结论。
- **迁移边界**：原论文预测细胞因子扰动后的多组学响应，不是从 DNA 序列预测游离型增强子活性，也未评估预训练基因组学模型的填充效应；跨供体或跨扰动条件的检索不能证明模型可泛化至未见细胞类型。
- **阅读时核实**：在 Parse10M 评估中，实验记忆的检索库如何按训练与测试划分构建，是否排除了来自留出供体或留出扰动条件的响应记录？

[原文](https://arxiv.org/abs/2612.50396)

作者：Yuanpeng Gao, Chengpeng Hu, Calvin Yu-Chian Chen
机构：当前 API 未提供机构信息

### 英文摘要

Virtual cell models aim to predict how cells respond to perturbations. Cytokine perturbations activate receptor-mediated signaling pathways that regulate gene expression and downstream protein changes, which are important to immune responses and intercellular communication. Despite recent advances in predicting transcriptional responses, modeling how cytokine signals propagate and induce changes across modalities remains challenging. Here, we introduce CytoMemOmics, a memory-augmented virtual cell agent for multi-omics cytokine perturbation response prediction. Mechanism Memory captures shared signaling mechanisms from biological priors and adapts signal propagation to the cellular context. Experiment Memory retrieves and aggregates historical experimental responses across donors and perturbation conditions to guide response prediction. Building on a multimodal Transformer, CytoMemOmics jointly predicts perturbation responses in the transcriptome, surface proteome, and secretome. The agent selectively revises predictions using experimental evidence and can revisit Mechanism Memory based on feedback. Across seven datasets spanning three modalities, CytoMemOmics achieves competitive or superior performance. On Parse10M, CytoMemOmics achieves a Pearson delta correlation of 0.862, outperforming all evaluated baselines. Ablation studies further demonstrate the complementary contributions of the two memory modules.

---

## 3. CellExam: Evaluating Large Language Models Across Five Single-Cell Tasks

arXiv · 预印本 · 2026-12-31 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：基准直接覆盖单细胞扰动响应预测，并用线性基线对照通用语言模型和单细胞基础模型，但不涉及 DNA 序列建模或 padding。
- **任务与验证范围**：单细胞基因名列表及相关表达信息 → 细胞注释、细胞间互作、扰动、微环境和谱系五类问题的答案。基准覆盖人和小鼠的18个公开数据集，共6,803道题、13项子任务；具体细胞体系及是否采用留出细胞类型的划分来检验跨细胞类型泛化，摘要未说明。
- **核心方法**：构建单细胞问答基准，对比10个大语言模型、2个单细胞基础模型和2个线性模型，并评估模型对基因名与表达值的依赖。
- **主要发现与证据**：表现最好的大语言模型在五类任务上均超过随机选择，但在线性基线占优的9项子任务中，没有一个大语言模型超过该基线。大语言模型主要依赖基因名，在答案取决于实测细胞状态时表现较差；其先验知识在细胞注释、细胞间互作和根据响应识别扰动时约相当于数百个标注样本，而在预测扰动影响哪些基因时仅约相当于2个标注样本。
- **可借鉴点（研究建议）**：建议在同一增强子的跨细胞类型预测中固定DNA序列、置换细胞类型对应的虚拟表观遗传特征，并与仅用序列的基线比较，以检验模型是否利用了细胞类型特异的输入信息。
- **迁移边界**：可迁移的是区分模型先验与样本特异输入贡献的评估思路；原论文研究的是基于基因名和表达信息的单细胞问答，并未验证DNA序列到游离型增强子活性的预测、虚拟表观遗传特征的效用或填充策略的影响，也不能据此推断增强子预测可泛化到未见细胞类型。
- **阅读时核实**：原文在估计表达值的独立贡献时，是否固定了基因集合及其呈现顺序，以排除模型从基因筛选或排序中间接获得表达信息？

[原文](https://arxiv.org/abs/2612.49864)

作者：Zehong Wang, Xiaoguang Guo, Ziming Li et al. (10 authors)
机构：当前 API 未提供机构信息

### 英文摘要

Single-cell studies rest on five common analyses, namely cell annotation, cell-cell interaction, perturbation, microenvironment, and lineage. Large language models (LLMs) offer a new route to these analyses, because they carry the knowledge of the literature and can read a cell as a list of gene names. This knowledge, however, describes genes in general, such as the cell types they mark, whereas the answer in an analysis often depends on the measured state of the cells. It is therefore unclear whether and how well LLMs can carry out these analyses. Here we present CellExam, a benchmark of 6,803 questions in five tasks from 18 public human and mouse datasets, and we evaluate ten LLMs, two single-cell foundation models, and two linear models. We draw four takeaways. (1) The best LLMs exceed random selection in all five tasks, but a linear model is ahead of every LLM in 9 of the 13 subtasks. (2) The knowledge of an LLM is worth hundreds of labeled examples in cell annotation, cell-cell interaction, and identifying a perturbation from its response, but only about two in predicting which genes a perturbation changes. (3) LLMs answer mainly from the gene names, not from the expression values. (4) LLMs do well when textbook knowledge of the shown genes gives the answer, but poorly when the answer depends on the measured state of the cells. We release the questions, the answers of all models, and the construction pipeline as a common yardstick for future LLMs and agents.

---

## 4. A Structure-Aware Pre-trained Language Model Can Improve RNA Secondary Structure Prediction

arXiv · 预印本 · 2026-12-31 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：结构感知 RNA 语言模型直接契合生物序列表征学习兴趣，但研究的是 RNA 二级结构，而非 DNA 调控功能或 padding 策略。
- **任务与验证范围**：RNA 序列 → RNA 二级结构；物种和细胞体系摘要未说明；在源自 PDB 的 RNA 二级结构基准及 CASP16 盲测集上验证，是否跨细胞类型评估摘要未说明。
- **核心方法**：SSR-LM 是一个在 11 亿条 RNA 序列上预训练的 6.5 亿参数语言模型，通过结构感知的片段掩码任务显式融入 RNA 二级结构基序。
- **主要发现与证据**：作者构建了规模约为已有数据集 3 倍的 PDB 来源基准，并报告 SSR-LM 在该基准和 CASP16 盲测集上的 F1 分别为 0.754 和 0.635，达到当时最优水平；摘要未列出具体基线及其分数。
- **可借鉴点（研究建议）**：可借鉴其将生物学先验纳入预训练任务的思路，在控制模型规模和训练数据量的条件下，检验引入虚拟表观遗传信号作为辅助监督能否改善增强子活性预测；这是待验证的研究建议。
- **迁移边界**：原论文验证的是 RNA 序列到二级结构的预测，不是 DNA 序列到游离型增强子活性的预测；预训练时的片段掩码也不同于批处理中的填充，因此这些结果不能证明跨细胞类型泛化，也不能说明填充对预测的影响。
- **阅读时核实**：在模型规模、预训练数据和训练预算相同的条件下，结构感知片段掩码相较普通片段掩码能带来多大的 F1 增益？

[原文](https://arxiv.org/abs/2612.50359)

作者：Hao Wu, Hongtai Jing, Tao Shen, Sheng Xu, Yu Cheng, Siqi Sun
机构：当前 API 未提供机构信息

### 英文摘要

Accurate prediction of RNA secondary structure is a fundamental yet challenging task in computational biology, crucial for deciphering RNA's functional capabilities. While recent deep learning methods show promise, they are often limited by their failure to explicitly integrate structural information during pre-training and by the scale of their models and datasets. Here, we introduce the Secondary Structure-Aware RNA Language Model (SSR-LM), a 650M-parameter language model pre-trained on 1.1 billion RNA sequences. Our Secondary Structure-Aware Span Masking (SSM) pre-training task explicitly integrates structural motifs into the model. To address the lack of a comprehensive benchmark for evaluating model performance on real structures, we construct a new, large-scale PDB-derived RNA secondary structure dataset, three times larger than existing ones. Comprehensive evaluation demonstrates that SSR-LM achieves state-of-the-art performance, attaining an F1 score of 0.754 on our new PDB benchmark and 0.635 on the CASP16 blind test set, showcasing its robust performance.

---

## 5. Plcg2 Deficiency Leads to Sex-Associated Divergent Effects on Glial Transcriptomes.

Glia · 期刊文献 · 2027-01-01 · 相关性 6/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：公开的胶质细胞单细胞转录组图谱可用于探索遗传扰动响应如何随细胞类型和性别变化，但论文未提出响应预测模型。
- **任务与验证范围**：野生型、Plcg2 杂合缺失和纯合缺失小鼠脑的单细胞 RNA 测序数据 → 按基因型和性别划分的胶质细胞转录状态图谱及通路与网络分析结果。研究在无淀粉样蛋白或 tau 病理的小鼠脑中开展，涉及小胶质细胞和星形胶质细胞；分析覆盖多种细胞类型，但是否开展独立验证或跨细胞类型泛化检验，摘要未说明。
- **核心方法**：基于单细胞转录组开展基因型与性别的交互分析及性别分层分析，并结合通路富集、共表达和细胞间通讯推断刻画胶质细胞状态。
- **主要发现与证据**：小胶质细胞和星形胶质细胞中与 Plcg2 基因型相关的转录变化富集于神经退行性疾病相关通路、氧化磷酸化和蛋白质稳态通路；交互与分层分析显示，多条通路在雌雄小鼠中的变化不同。共表达与通讯推断还提示胶质细胞信号网络存在性别相关差异，研究已公开转录状态图谱。
- **可借鉴点（研究建议）**：无明显直接启发
- **迁移边界**：该研究刻画的是小鼠脑胶质细胞的转录响应，不是由 DNA 序列或虚拟表观遗传特征预测游离型增强子活性；多细胞类型分析不等于跨细胞类型预测验证，也不能据此判断预训练基因组模型的填充效应。
- **阅读时核实**：基因型与性别的交互检验是否以小鼠个体为生物学重复，而非把同一只小鼠的多个细胞视为独立重复？

[原文](https://pubmed.ncbi.nlm.nih.gov/43001663/) · [DOI](https://doi.org/10.1002/glia.70252)

作者：Kelly A Hartigan, Luke C Dabin, Holly N Kersey et al. (10 authors)
来源标注的末位/通讯作者：Jungsu Kim
机构：Indiana University School of Medicine, Stark Neuroscience Research Institute, Indianapolis, Indiana, USA

### 英文摘要

Plcg2 encodes an intracellular phospholipase C signaling enzyme expressed predominately in microglia in the brain. Genome-wide association studies implicate PLCG2 in Alzheimer's disease (AD) risk and loss of Plcg2 alters amyloid pathology in mouse models. However, the physiological impact of Plcg2 loss remains unclear. To address this gap, we performed single-cell RNA sequencing (scRNA-seq) of wild-type, heterozygous, and homozygous Plcg2-deficient mouse brains in the absence of amyloid or tau pathology. Our analyses generated a comprehensive, publicly available atlas of glial transcriptomic states across genotypes and sexes. Genotype-associated changes in microglia and astrocytes were enriched in neurodegenerative disease-related pathways, as well as oxidative phosphorylation and proteostasis pathways. Genotype-by-sex interaction and sex-stratified analyses revealed divergent regulation of many of these pathways in males and females, while co-expression and cell-cell communication analyses identified additional sex-associated differences in glial signaling networks. Overall, these data provide a framework for understanding how variation in PLCG2 function may shape glial biology and modify pathways relevant to neurodegenerative disease in a sex-associated manner.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-30 00:00, 2027-01-02 00:00) UTC；抓取 arxiv 30/biorxiv 148/pubmed 228 → 粗筛 58 篇 → LLM 选中 5 篇；arXiv 独立窗口 [2026-12-30 00:00, 2027-01-02 00:00) UTC


**本次 API 用量**　gpt-6.2-sol 输入 29,725 token（含缓存 0），输出 8,955 token，按标准短上下文价格估算 $0.1490（抵扣赠金前）。

[查看实际用量](https://platform.openai.com/usage) · [查看赠金余额](https://platform.openai.com/settings/organization/billing/credit-grants)
