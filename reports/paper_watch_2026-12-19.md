# Paper Scout 日报 2026-12-19

共推荐 **3** 篇论文。

## 1. EnhancerAtlas 3.0: an expanded resource for enhancer annotation and target gene prediction across 1627 tissue/cell types in 26 species.

Nucleic acids research · 期刊文献 · 2026-12-18 · 相关性 7/10

**研究关联：当前课题直接相关**

- **为什么值得看**：覆盖26物种1627种组织/细胞类型的增强子注释与增强子-基因预测资源，直接为我的跨细胞类型增强子活性预测项目提供训练与评估数据。
- **任务与验证范围**：输入：26物种、1627组织/细胞类型的45,664个数据集（覆盖23种高通量实验技术的多通道增强子证据）→ 输出：共识增强子注释（40,364,393个）与增强子-靶基因调控关系预测（30,301,147对，覆盖602组织/细胞类型）。物种/细胞体系：人、小鼠、果蝇等26物种。验证范围：整合策略在特定组织基准测试（小鼠前脑、人胎儿心脏）；增强子-基因预测经自验证与跨样本测试；跨细胞类型/跨物种泛化摘要未说明
- **核心方法**：基于Dice系数的多通道增强子证据加权整合生成共识增强子注释，增强子-靶基因预测通过评估17种机器学习算法选出LightGBM（人/鼠）与随机森林（果蝇）
- **主要发现与证据**：证据整合策略在小鼠前脑达AUROC 0.8078、人胎儿心脏0.8922；LightGBM与随机森林在自验证及跨样本测试中为最优模型，分别生成人16,963,998、鼠12,418,492、果蝇918,657对增强子-基因关系；相对2.0版新增17物种与11种实验技术
- **可借鉴点（研究建议）**：该库跨1627组织/细胞类型的共识增强子注释或可作为我序列→活性预测任务的多细胞类型监督标签来源（此为我的推测，论文未验证其作为序列模型训练标签的适用性）
- **迁移边界**：原论文任务是依赖已有实验数据的证据整合注释与增强子-基因关系预测，非DNA序列→功能预测；其AUROC是证据整合在特定组织的表现，不能等同于序列模型性能；摘要未证明模型跨细胞类型泛化，且完全不涉及预训练模型padding问题，不能直接迁移到我的序列模型任务
- **阅读时核实**：共识增强子注释是否提供细胞类型特异的定量活性/强度信息（而非仅二元存在标记），其标签质量能否支撑跨细胞类型增强子活性预测的监督学习？

[原文](https://pubmed.ncbi.nlm.nih.gov/43208860/) · [DOI](https://doi.org/10.1093/nar/gkag1277)

摘要提供的链接（未核验可用性）：[资源 1](http://singlecelldb.com/EnhancerAtlas3/indexv3.php)

作者：Yumei Xian, Zhigang Xia, Yingmei Li et al. (18 authors)
来源标注的末位/通讯作者：Tianshun Gao
机构：Clinical Research Center, HuiYa Hospital of The First Affiliated Hospital, Sun Yat-sen University, Huizhou 516081, China

### 英文摘要

Enhancers are core noncoding cis-regulatory elements governing tissue/cell type specific gene expression and development, yet systematic identification at the genome-wide level remains constrained by limited integration of data from diverse technologies and species. We constructed EnhancerAtlas 3.0 (http://singlecelldb.com/EnhancerAtlas3/indexv3.php), a substantially expanded resource integrating enhancer annotation, and target gene prediction, and systematically benchmarked integration strategies. A Dice coefficient-based weighted integration of multi-track enhancer evidence was developed, reaching the competitive AUROC of 0.8078 for mouse forebrain and 0.8922 for human fetal heart. Integrating 45 664 datasets from 26 species and 1627 tissue/cell types via 23 high-throughput experimental technologies, we generated 40 364 393 consensus enhancers, predicted 30 301 147 enhancer-gene interactions across 602 tissue/cell types, and added 17 species and 11 new technologies relative to EnhancerAtlas 2.0. For enhancer-gene prediction, evaluation of 17 machine learning algorithms led to selection of LightGBM (human/mouse) and Random Forest (fly) as top-performing models in self-validation and cross-sample testing, generating 16 963 998, 12 418 492, and 918 657 enhancer-gene interactions in human, mouse, and fly, respectively. A web database with search, analysis, and visualization modules was implemented. The integration of multi-track enhancer evidence with systematic benchmarking establishes EnhancerAtlas 3.0 as a comprehensive resource of unprecedented scale, facilitating enhancer discovery, functional prioritization, and interpretation of disease-associated variants.

---

## 2. TmBench: Assessing protein language models for predicting protein thermal stability

bioRxiv · 预印本 · 2026-12-18 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统评估蛋白质语言模型的热稳定性预测，揭示模型实际学到的是生物体生长温度等混淆因素、在严格评估协议下性能大幅下降，与我关注的生物序列基础模型评估与泛化问题高度同构。
- **任务与验证范围**：输入：蛋白质序列（经 pLM 编码）→ 输出：蛋白质热稳定性（熔解温度）预测值；体系：跨多物种的异构数据（热蛋白质组分析 TPP、低通量示差扫描量热 DSC 等）；验证范围：按生物体切分评估、外部未见数据集、合成数据变换压力测试；不涉及细胞类型体系（摘要未说明具体物种清单与数据规模）
- **核心方法**：基准与评估方法学研究：构建异构热稳定性基准 TmBench，通过按生物体切分、外部数据集和合成变换压力测试等严格评估协议，系统检验 pLM 预测器的泛化能力与混杂偏差（而非提出新模型）
- **主要发现与证据**：在更严格评估协议下，多数 SOTA 方法及自微调 pLM 性能显著下降；按生物体评估时大幅下滑，表明模型倾向预测生物体生长温度而非蛋白质熔解温度（两者仅不完全相关）；在外部未见数据上进一步下降，说明常规交叉验证不足以消除此类偏差；摘要未给出具体性能数值
- **可借鉴点（研究建议）**：提示我的增强子活性/虚拟表观遗传特征模型可能同样学到细胞类型层面的全局信号而非增强子序列内在特征，可借鉴其按细胞类型切分、外部数据集与压力测试的评估设计来检验——这是基于其结论的推测性建议，论文本身未涉及 DNA 序列任务
- **迁移边界**：原论文混杂因素是生物体生长温度（蛋白质层面属性 vs 生物体层面属性），我的任务是 DNA 序列→跨细胞类型增强子活性，混杂结构不同（细胞类型身份 vs 序列内在调控逻辑）；其'交叉验证不足'的结论不能直接外推到增强子预测，padding 影响属于另一类序列伪影，均需在自己的任务上另行验证
- **阅读时核实**：按生物体切分的具体协议如何防止数据泄漏，以及支持'模型学到的是生长温度而非熔解温度'的直接证据是什么（例如控制生长温度后同一生物内的比较或特征归因分析）？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.11.772873v1) · [DOI](https://doi.org/10.64898/2026.12.11.772873)

作者：Coolen, G., Rooman, M., Pucci, F.
来源标注的末位/通讯作者：Fabrizio Pucci
机构：Université Libre de Bruxelles

### 英文摘要

Recent advances in protein language models (pLMs) have led to a wide range of methods for predicting protein thermal stability, often reporting remarkably high performance. In this work, we introduce TmBench, a new benchmark dataset designed to rigorously assess the prediction and generalization capabilities of such pLM-based models. TmBench integrates heterogeneous data sources, ranging from proteome-wide thermal proteome profiling to low-throughput differential scanning calorimetry, enabling evaluation across diverse experimental settings. We showed that many state-of-the-art methods, as well as in-house fine-tuned pLM-based models, perform substantially worse under more stringent evaluation protocols. In particular, their performance drops markedly when evaluated on a per-organism basis, highlighting a tendency to predict the organism's growth temperature rather than the protein's melting temperature, two biophysical quantities that are only imperfectly correlated. Stress tests based on synthetic data transformations further confirm these findings. Moreover, when evaluated on external datasets containing previously unseen data, performance declines even further, indicating that common cross-validation strategies are insufficient to mitigate such biases. Our results reveal fundamental limitations in current evaluation practices and emphasize the need for more robust benchmarks. TmBench provides a valuable resource for developing next-generation models capable of disentangling organism- and protein-level signals and accurately capturing the determinants of protein thermal stability, ultimately supporting protein engineering efforts aimed at improving protein thermal resistance.

---

## 3. KmerFormer: k-mer Transformers for Short-Read Metagenomic Taxonomic Classification and Systematic Comparison with Genomic Foundation Models

bioRxiv · 预印本 · 2026-12-18 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统比较基因组基础模型（NT-v2+LoRA）与从头训练transformer在不同k-mer tokenization、训练预算和基因组分歧度下的表现，与我评估基础模型输入策略（padding）的项目在方法学上高度平行。
- **任务与验证范围**：输入：k-mer 分词的宏基因组短读段（6-mer/13-mer）；输出：属级分类标签及群落水平丰度分析。体系：肠道与土壤微生物宏基因组。验证范围：肠道/土壤两套基准、与训练参考分歧度递增的测试基因组、参考覆盖不全的群落分析；为跨环境（肠道 vs 土壤）验证，无细胞类型维度（微生物分类任务）；读段长度等细节摘要未说明。
- **核心方法**：从零训练的 k-mer Transformer 分类器（KmerFormer：最多 29 层 pre-norm、两层分类头、反向互补增广），在统一评测协议下与 LoRA 适配的预训练基础模型 NT-v2、MetaTransformer 及 Kraken 2 系统对比。
- **主要发现与证据**：标注读段稀缺时 NT-v2 领先；50M 读段预算下 KmerFormer（用 NT-v2 的 6-mer 分词器）在参考来源肠道读段上达 69.5% vs NT-v2 的 67.1%，参数量少 77 倍，土壤上高/低预算间出现同样的相对性能反转；13-mer 在分布内更准，但测试基因组分歧增大时 6-mer 明显更优；分歧增大时 Kraken 2 越来越多读段不分配，而无置信度阈值的神经分类器全部分配。
- **可借鉴点（研究建议）**：（对本人研究的推测性建议）其“预训练 vs 从零训练随数据预算反转”与“分词粒度随分布偏移反转”的系统评测框架，可借鉴用于我评估预训练基因组学模型在增强子任务上跨细胞类型泛化时的模型/分词器选择实验设计。
- **迁移边界**：原论文任务为微生物属级读段分类，分布偏移轴是基因组分歧度；我的任务是真核增强子序列到功能映射（依赖调控基序语法与染色质上下文），偏移轴是细胞类型。其 k-mer 长度与分歧度的结论、预训练/从零训练的数据预算权衡均未在增强子或跨细胞类型场景下验证，不能当作已证明的迁移结论；摘要未涉及 padding 处理。
- **阅读时核实**：原文如何量化与控制“与训练参考基因组的分歧度”（如按 ANI 分箱选取测试基因组）？6-mer 在高分歧下的优势是否排除了词表大小与模型容量的混淆（13-mer 词表远大于 6-mer）？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.18.775114v1) · [DOI](https://doi.org/10.64898/2026.12.18.775114)

作者：Yang, M.-J., Chen, C.-Y., Yen, T.-Y., Liu, J. T.-Y.
来源标注的末位/通讯作者：Joyce Tzu-Yu Liu
机构：National Taiwan University

### 英文摘要

Short-read metagenomic taxonomic classification increasingly relies on machine learning, but published comparisons differ in training data, tokenization, and evaluation design, and often evaluate reads simulated from the training reference genomes. We introduce KmerFormer, a transformer trained from scratch for genus-level short-read classification that extends MetaTransformer with up to 29 pre-norm layers, a two-layer classification head and reverse-complement augmentation. We compare KmerFormer with Nucleotide Transformer v2 (NT-v2), a pre-trained genomic foundation model adapted with LoRA, MetaTransformer, and Kraken 2. Evaluations cover gut and soil benchmarks, genomes with varying degrees of divergence from the training references within known genera, and community-level profiling under incomplete reference coverage. NT-v2 leads KmerFormer when labeled reads are scarce. At a 50M-read budget, however, KmerFormer using NT-v2's 6-mer tokenizer reaches 69.5% versus 67.1% for NT-v2 on reference-derived gut reads while storing 77x fewer parameters. The same shift in relative performance occurs between the tested low and high training budgets on soil. Exact 13-mer KmerFormer also outperforms MetaTransformer on reference-derived gut reads at the same 50M-read budget. Longer 13-mers yield higher in-distribution accuracy, but this advantage reverses as test genomes become more divergent from the training references, with 6-mers retaining substantially higher accuracy. As divergence increases, Kraken 2 increasingly leaves reads unassigned, whereas neural classifiers without confidence thresholds assign every read, highlighting distinct trade-offs among read classification, abundance estimation, and taxon detection. These results support KmerFormer as a practical from-scratch alternative when labeled data are abundant and show that model and tokenizer selection should account for divergence from the training references, computational resources, and the intended task.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-16 00:00, 2026-12-19 00:00) UTC；抓取 arxiv 33/biorxiv 168/pubmed 58 → 粗筛 29 篇 → LLM 选中 3 篇；arXiv 独立窗口 [2026-12-16 00:00, 2026-12-19 00:00) UTC
