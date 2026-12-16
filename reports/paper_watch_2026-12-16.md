# Paper Scout 日报 2026-12-16

共推荐 **7** 篇论文。

## 1. Regulatory INDEL Prioritization in SNV-Dominated Immune-Associated GWAS Loci

bioRxiv · 预印本 · 2026-12-15 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：用深度学习增强子模型（TREDNetV2）联合评分GWAS位点SNV与INDEL的调控效应并以MPRA验证，正属于调控变异效应预测与增强子建模领域，与AlphaGenome/CREsted一类工作同脉络。
- **任务与验证范围**：输入：人类免疫相关 GWAS 位点处的 SNV 与 INDEL（含强 LD 代理变异）及其侧翼序列；输出：变异的预测调控效应分数与优先级排序。模型训练与 MPRA 实验验证均在 K562 单一细胞类型下进行，未涉及跨细胞类型验证；训练数据细节与其他细胞系摘要未说明。
- **核心方法**：基于深度学习增强子模型 TREDNetV2 的变异效应预测范式，采用移位增强（shift-aware/shift augmentation）训练策略，对同一 LD 区块内 SNV 与 INDEL 联合打分并排序。
- **主要发现与证据**：在 6,472 个免疫相关 GWAS lead INDEL 中，400 个独立超过汇总预测效应阈值，374 个 LD 区块仅 INDEL 达标而全部 SNV 代理未达标；对 4,542 个 K562 活跃元件 MPRA 实测的 INDEL，预测与实测效应高度一致（P<10^-72）；移位增强使绝对效应 top 5% 变异的方向一致性从 53.9% 升至 76.8%，并正确恢复 GATA2 增强子缺失的破坏方向。
- **可借鉴点（研究建议）**：移位增强通过扰动变异在输入窗口中的相对位置显著提升方向一致性，提示我可在 padding 实验中类似地系统改变序列在固定长度输入窗口内的位置与两侧上下文长度，以检验预训练模型对 padding 与位置偏移的敏感性——此为针对我课题的推测性建议，论文本身未研究 padding。
- **迁移边界**：原论文任务是在 K562 单细胞类型下对 GWAS 位点变异做效应打分与优先级排序，与我的跨细胞类型增强子活性预测、虚拟表观遗传特征建模及预训练模型 padding 评估在任务目标上不同；移位增强带来的收益仅在 TREDNetV2 + K562 + 变异打分场景中验证，能否迁移到其他预训练架构（如 Enformer 类长上下文模型）或其他细胞类型均未证明，不应视为已成立的结论。
- **阅读时核实**：移位增强的具体实现：是对变异在输入窗口内的位置做随机平移（等效于改变两侧侧翼/padding 上下文长度），还是其他形式？原文是否系统量化了变异到窗口边缘的距离（即有效 padding 长度）对预测分数与方向判定的影响？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.12.773111v1) · [DOI](https://doi.org/10.64898/2026.12.12.773111)

作者：Chugh, V., Huang, D., Ovcharenko, I.
来源标注的末位/通讯作者：Ivan Ovcharenko
机构：National Institutes of Health (NIH)

### 英文摘要

Interpreting noncoding variation connects disease associations to regulatory mechanisms. Analyses focused on single-nucleotide variants (SNVs) can result in linked insertions and deletions (INDELs) being unaccounted for. We compared shift-aware TREDNetV2 training strategies and jointly scored SNVs and INDELs at genome-wide association study (GWAS) loci. Among 6,472 immune-associated GWAS lead INDELs with all proxies in strong linkage disequilibrium scored, 400 uniquely met a pooled predicted-effect threshold. In 374 blocks, the INDEL passed while all linked SNV proxies fell short. Prioritization increased with INDEL length, although 78.3% altered five or fewer bases. Across three K562-trained enhancer models, top-ranked INDELs showed higher enrichment estimates for immune and blood-cancer GWAS associations than top-ranked SNVs. Prioritized INDELs and SNVs highlighted shared immune programs; top-ranked INDELs showed greater FOXO3 and FUS binding disruptions than SNVs. Across 4,542 INDELs measured by a massively parallel reporter assay in K562-active elements, regulatory-impact predictions matched measured effects (P < 10^(-72)). Under shift augmentation, direction concordance rose from 53.9% overall to 76.8% in the top 5% by absolute predicted effect. In particular, predictions recovered the disruptive direction of a causal GATA2 enhancer deletion. These findings support joint SNV-INDEL scoring to prioritize regulatory candidates for functional follow-up.

---

## 2. Using multi-agent reinforcement learning to infer virtual cell models representing cell dynamics and interactions with CellTRIP

bioRxiv · 预印本 · 2026-12-15 · 相关性 7/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：用多智能体强化学习推断虚拟细胞模型以刻画细胞动态并支持in-silico扰动，同时命中我virtual cell与single-cell perturbation两个兴趣点。
- **任务与验证范围**：输入：单细胞尺度基因表达数据（含时间/空间维度，含模拟与真实数据集）→ 输出：可模拟细胞动态的虚拟细胞模型，用于预测药物处理后癌细胞的发育相关基因表达变化、重建果蝇胚胎发育时空过程，并通过 in-silico 扰动优先排序与时空动态相关的基因。物种/体系：癌细胞（药物处理）、果蝇胚胎、模拟数据，具体癌症类型摘要未说明。验证范围：在模拟与真实数据上做了 benchmark；是否跨细胞类型/跨条件泛化摘要未说明。
- **核心方法**：将每个细胞建模为强化学习环境中的独立 agent，用 self-attention 刻画细胞间交互、以定向奖励优化，从单细胞数据推断动态虚拟细胞模型（多 agent RL + 自注意力范式）。
- **主要发现与证据**：在模拟与真实基因表达数据上声称优于基线（摘要未给出基线名称与具体数字），并完成两项应用验证：预测癌细胞药物处理后的发育性基因表达变化、果蝇胚胎发育的时空重建；in-silico 扰动可用于单细胞水平优先排序时空动态相关基因。
- **可借鉴点（研究建议）**：可推测借鉴其“虚拟表征 + in-silico 扰动”的评估思路：虚拟表观遗传特征或许也能通过扰动检验其是否编码真实调控信息，而非仅作静态预测输入——这是对我研究的推测，论文并未在序列/增强子任务上验证此点。
- **迁移边界**：原论文处理细胞×基因表达矩阵的动态建模，与我的 DNA 序列→增强子活性预测及预训练模型 padding 分析在数据模态（表达谱 vs 序列）和任务性质（动态模拟 vs sequence-to-function）上均不同，多 agent RL 框架不能直接迁移；其跨细胞类型/跨条件泛化在摘要中也未证明，任何向增强子场景的迁移都属未经验证的重新构想。
- **阅读时核实**：CellTRIP 对药物处理后基因表达变化的预测是否在训练中未见过的药物或细胞类型上验证过（即跨条件/跨细胞类型泛化），还是仅在训练分布内评估？

[原文](https://www.biorxiv.org/content/10.1101/2025.11.21.689815v1) · [DOI](https://doi.org/10.1101/2025.11.21.689815)

作者：Kalafut, N. C., He, C., Sheng, J., Chandrashekar, P. B., Choi, J. J., Wang, D.
来源标注的末位/通讯作者：Daifeng Wang
机构：University of Wisconsin-Madison

### 英文摘要

Cells and cell environments are highly dynamic. Recent single-cell-scale gene expression data capture changes across conditions, temporally or spatially. Emerging approaches like virtual cells use these data to learn useful representations of individual cells, but these representations are typically static and overlook underlying cell dynamics. To address this, we developed CellTRIP, a multi-agent reinforcement learning method that infers a virtual cell model to simulate the cell dynamics underlying single-cell data. It models cells as individual agents in a reinforcement learning environment, optimized through self-attention and targeted rewards. We applied and benchmarked CellTRIP on simulated and real gene expression datasets. We predicted developmental gene expression changes after drug treatment in cancer cells, and performed spatiotemporal reconstruction of Drosophila embryonic development, demonstrating its outperformance and broad applicability. Interactive manipulation of CellTRIP environments, including in-silico perturbation, can also be used to prioritize genes relevant to spatial and temporal dynamics at the single-cell level.

---

## 3. PertRake: Calibrated Poisson raking enables efficient single-cell perturbation prediction

bioRxiv · 预印本 · 2026-12-15 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：单细胞化学扰动响应预测的计算方法，直接命中我 single-cell perturbation 的研究方向，且强调对未见药物组合/细胞系的泛化。
- **任务与验证范围**：输入：匹配的对照单细胞表达谱 + 扰动条件（药物/组合）；输出：预测的处理后单细胞表达谱（细胞群体分布）。体系：细胞系 + 化学药物扰动（Tahoe-100M 数据集），物种摘要未说明。验证范围：13,630 个测试条件，覆盖未见药物组合、未见细胞系、未见药物、双重未见对四类泛化任务，并含外部数据集验证；跨细胞系泛化有明确验证，原代细胞类型摘要未说明。
- **核心方法**：三段式解耦管线：神经锚点网络预测处理后基因比例目标，变分自编码器将对照细胞映射为平滑正基线，再用带经验文库大小采样的校准 Poisson raking（迭代比例拟合）将细胞调整至目标比例，以保留对照共表达结构与 droplet 过散度。
- **主要发现与证据**：在 Tahoe-100M 的 13,630 个测试条件、四类未见泛化任务上全部排名第一，以紧凑架构和快速推理超过更大更慢的深度基线；仅线性 ridge 回归 + Poisson raking 的组合即超过所有已测深度基线；同时恢复单细胞异质性、细胞周期位移与跨细胞系通路差异，并在外部数据集上泛化。
- **可借鉴点（研究建议）**：对我的研究属推测性建议而非论文已证明结论：在评估预训练基因组学模型与 padding 影响时，应纳入'简单模型+统计校准'的强基线以剥离预训练与模型规模的真实贡献，并可考虑'先预测中间可解释目标、再校准到最终输出'的解耦思路用于虚拟表观特征到增强子活性的建模。
- **迁移边界**：原论文处理的是无配对、稀疏、过散度的单细胞计数数据上的扰动预测，与我的 DNA 序列到增强子活性/虚拟表观特征任务在输入模态（细胞图谱 vs 核酸序列）与输出形态（计数分布 vs 连续功能信号）上均不同；Poisson raking 的计数校准机制不直接迁移到序列-功能回归，'简单基线胜过深度模型'仅在扰动预测任务上成立，不能视为序列任务、padding 影响或跨细胞类型增强子泛化的已证明结论；可迁移的仅是评测方法论（强基线对照、校准思想、解耦设计）。
- **阅读时核实**：需核实：摘要中四任务排名第一所依据的评测指标具体是什么——是否为 Wasserstein/R² 等分布距离类指标，这类指标是否在构造上天然有利于'保留对照分布、仅重调基因比例'的 raking 类方法，从而使与深度基线的比较系统性偏向 PertRake？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.13.773759v1) · [DOI](https://doi.org/10.64898/2026.12.13.773759)

作者：Jiang, X., Shen, Y., Cao, G., Feng, C., Chen, M.
来源标注的末位/通讯作者：Ming Chen
机构：Zhejiang University

### 英文摘要

Predicting how individual cells respond to chemical perturbations is essential for studying drug mechanisms and untested contexts. Because single-cell sequencing is destructive, treated and control profiles are unpaired, sparse, and noisy, so single networks modeling population shifts and cell distributions simultaneously often trail simple baselines or distort count variance. Yet most chemical exposures remodel gene expression atop existing control co-expression, while population aggregation sharply reduces undersampling noise. Here we present PertRake, which decouples prediction through an explicit population target: a neural anchor predicts treated gene proportions, while a variational autoencoder maps matched control cells onto smooth positive baselines. Calibrated Poisson iterative proportional fitting with empirical library size sampling then adjusts these cells to the target proportions, preserving native co-expression and droplet overdispersion. Across 13,630 Tahoe-100M test conditions covering unseen combinations, cell lines, drugs, and doubly unseen pairs, PertRake ranks first on all four tasks with a compact architecture and fast inference, surpassing larger and slower deep baselines. Even pairing linear ridge regression with Poisson raking outperforms every tested deep baseline, underscoring the strength of calibrated raking. PertRake also recovers single-cell heterogeneity, cell cycle shifts, and pathway differences across cell lines, and generalizes on external datasets.

---

## 4. When Does a Second Sequencing Technology Help? Late Fusion of Technology-Specific DeepVariant Models under Reduced Coverage

bioRxiv · 预印本 · 2026-12-15 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统打包并基准测试23个RNA深度学习模型（含10个基础模型），直接涉及生物序列基础模型嵌入的评估与序列到功能预测。
- **任务与验证范围**：输入：Illumina 短读与 ONT 长读各自 DeepVariant 模型产生的候选变异及其基因型概率/内部表示 → 输出：候选变异的分类决策（离线评估，非端到端）。体系：人类 Genome in a Bottle 样本，留出一个体做跨个体验证，覆盖度 40x–5x；无细胞类型维度（生殖系变异检测）；样本数量摘要未说明。
- **核心方法**：模块化后期融合：保持各测序技术专用 DeepVariant 模型完全不变，在其输出或内部表示之上训练轻量级分类头（含按输入可用性分组的独立输出头）进行融合判别。
- **主要发现与证据**：融合在所有覆盖度下均降低分类错误，且增益随覆盖度下降而增大：5x ONT 视图中位误分类候选数由 9,825 降至 3,420；仅融合两模型基因型概率在 10x 以上有竞争力但 5x 不稳定，融合内部表示并按可用性分组输出的头最稳定；端到端对最终变异检测的影响留待后续评估。
- **可借鉴点（研究建议）**：「冻结既有模型 + 轻量融合头（可按输入可用性分组）」的模块化范式可推测性借鉴到我的研究：融合多个预训练基因组学模型（或多种虚拟表观遗传特征）的输出/中间表示来预测增强子活性，而不必端到端微调；此为跨任务推测，论文未在增强子或序列功能预测上做任何验证。
- **迁移边界**：原论文任务是人类生殖系变异候选的离线分类，与我的 DNA 序列→增强子活性/虚拟表观遗传特征预测在输入模态、输出空间与噪声来源上均不同；其核心结论（融合增益随覆盖度降低而增大）依赖低覆盖测序噪声场景，不能视为在序列功能预测或 padding 处理上的已证明泛化；跨个体（留出一个体）验证也不等同于跨细胞类型或跨任务泛化。
- **阅读时核实**：待核实：融合内部表示的分类头具体抽取了 DeepVariant 的哪些中间层特征、维度与训练细节，以及「可用性分组」输出头如何构造——这决定该融合范式是否强绑定特定模型的内部结构，能否迁移到其他预训练基因组学模型。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.13.772561v1) · [DOI](https://doi.org/10.64898/2026.12.13.772561)

作者：Lazaro, J., Meseguer, L., Solis, M., Borrallo, A., Alvarez, E.
来源标注的末位/通讯作者：Javier Lazaro
机构：FSAS International Quantum Center, Fujitsu

### 英文摘要

Deep-learning variant callers such as DeepVariant are already highly accurate at standard sequencing coverage, which raises a practical question: when does a second sequencing technology still add value? We evaluate a modular late-fusion strategy for Illumina short reads and Oxford Nanopore Technologies (ONT) long reads. Each technology is processed by its own, unmodified DeepVariant model, and lightweight classification heads combine their outputs afterwards. The evaluation uses Genome in a Bottle samples with a held-out individual and coverage from 40x to 5x, and is performed offline on the candidates generated by DeepVariant. Fusion reduces classification errors at every coverage. The gain is small at 40x, where few errors remain, and grows as coverage decreases: at 5x in the ONT view, the median number of misclassified candidates falls from 9,825 with a single-technology head to 3,420 with fusion. Most of the gain occurs at candidates shared across technologies. Fusing only the genotype probabilities of the two models is competitive down to 10x but less stable at 5x, where a head that fuses their internal representations, with a separate output for each availability group, is the most stable. These findings support late fusion as a modular approach to combining existing technology-specific callers, while leaving its end-to-end impact on variant calling to future evaluation.

---

## 5. On Data-Regularized Entropic Optimal Transport and Exponentially-Tilted Joint Diffusion Models

arXiv · 预印本 · 2026-12-15 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：提出用单个联合扩散模型统一求解数据正则化熵最优传输，其核心应用之一正是单细胞扰动响应预测，与我single-cell perturbation兴趣直接相关。
- **任务与验证范围**：输入为带数据耦合（参考配对）的联合分布数据，训练单个指数倾斜联合扩散模型，输出为分布间的传输映射（如毒性分子→无活性分子、扰动前→扰动后细胞状态）；应用体系为分子化学、单细胞扰动响应、分子动力学，具体物种与数据集摘要未说明；验证覆盖三个跨领域任务，但未涉及基因组序列任务，是否跨细胞类型泛化摘要未说明。
- **核心方法**：用标准 score matching 训练单个指数倾斜联合扩散模型，理论上证明其等价于求解以数据耦合为参考的熵正则化最优传输问题，从而以单次训练替代迭代式 OT/Schrödinger Bridge 求解。
- **主要发现与证据**：理论上证明该解对移位边际最优，并通过互信息恒等式建立与经典熵OT方案的精确关系；实证上在分子解毒、单细胞扰动响应预测、分子动力学过渡路径采样三个任务上取得接近最优的性能（摘要未给出具体指标数字与基线明细）。
- **可借鉴点（研究建议）**：若我的课题未来需要跨细胞类型迁移表观基因组状态，或将'虚拟表观遗传特征'的生成建模为分布间耦合问题，可考虑'用单个联合扩散模型学习两分布耦合'的范式——这是对我研究的推测性建议，论文本身未涉及序列到功能预测或增强子任务。
- **迁移边界**：原论文是生成式分布间映射任务，依赖数据耦合/配对参考数据与score matching训练；我的任务是DNA序列→增强子活性的判别式预测及预训练模型padding影响评估，任务范式不同。其单细胞扰动预测虽属生物体系，但预测对象是扰动后的细胞响应而非调控元件活性，且论文未验证任何基因组序列或跨细胞类型增强子场景；padding问题与本文无关联。迁移该范式前需先确认是否存在可用的配对/耦合数据。
- **阅读时核实**：单细胞扰动响应实验中'数据耦合'具体如何构造——是否依赖配对的对照/处理样本？'接近最优'是相对哪些基线（如CellOT或Schrödinger Bridge类方法）、在什么指标上成立？

[原文](https://arxiv.org/abs/2612.24153)

作者：Marco Bertolini, Tuan Le, Djork-Arné Clevert
机构：当前 API 未提供机构信息

### 英文摘要

We show that any exponentially-tilted diffusion model trained on a joint distribution solves an entropy-regularized optimal transport (OT) problem with the data coupling as reference, which we denote ``data-regularized'' entropic OT problem. We show that our proposed solution is optimal with respect to shifted marginals and we derive its exact relation to the classical entropic OT plan through a mutual information identity. Thanks to the flexibility in choosing data couplings and cost functions, our framework readily applies across diverse domains in chemistry and biology that typically require computationally intensive OT or Schrödinger Bridge algorithms. Crucially, by training a single joint diffusion model with standard score matching, our approach avoids complex iterative training schemes while achieving near state-of-the-art performance on several challenging tasks: molecular detoxification (mapping toxic molecules to inactive counterparts), single-cell perturbation response prediction, and transition path sampling in molecular dynamics.

---

## 6. SCALER: A Unified Generative Framework for Virtual Embryo Modeling from Cell States to Tissue Organization

bioRxiv · 预印本 · 2026-12-15 · 相关性 6/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：虚拟胚胎/虚拟细胞的多尺度生成建模框架，直接对应我virtual cell的研究兴趣，并涉及扰动数据稀缺与泛化等关键问题。
- **任务与验证范围**：输入：离散且非配对的发育观测数据（含遗传扰动响应；具体数据模态摘要未说明）→ 输出：跨时间、空间与生物学尺度的细胞状态动态、细胞群组成变化及组织形态发生预测。物种/细胞体系摘要未说明（仅提及未来拟整合人类发育图谱与药物暴露数据）。验证范围为多预测任务的聚合评测及 VEC 2026 排行榜；是否跨细胞类型泛化摘要未说明，仅将'泛化到未见生物条件'列为待解决挑战。
- **核心方法**：SCALER（Shared Conditional Architecture for Latent Evolution and Reconstruction）：以共享条件架构驱动隐空间演化与重建的统一条件生成式框架，联合建模胚胎发育过程与遗传扰动响应。
- **主要发现与证据**：在多个预测任务上的聚合性能超过所有基线方法，并位列 2026 Virtual Embryo Challenge 临时排行榜第一；摘要未给出具体性能数值、基线方法名称或实验验证细节。
- **可借鉴点（研究建议）**：其'多任务聚合评测+社区基准排行榜'的评估范式，或可为跨细胞类型增强子活性预测设计统一、可比较的评测方案提供参考——此为对我研究的推测性建议，非本文已证明的结论。
- **迁移边界**：原论文处理的是细胞/组织尺度的多细胞时空发育动态与扰动响应建模，与我的 DNA 序列→增强子功能预测任务在输入模态与输出粒度上均不同；摘要未涉及序列输入、增强子活性或预训练模型 padding 问题，其向未见生物条件的泛化也只是挑战性目标而非已验证结论，方法不可直接迁移，仅范式层面（条件生成、统一评测）有参考价值。
- **阅读时核实**：SCALER 的输入数据模态与条件变量具体是什么——是否包含基因组序列输入，细胞状态/时间/扰动等条件如何编码，'隐空间演化'又是如何处理非配对观测的？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.09.772128v1) · [DOI](https://doi.org/10.64898/2026.12.09.772128)

作者：IterMIX Labs Team,, Wang, C., Chen, X.
来源标注的末位/通讯作者：Chenlong Wang
机构：IterMIX Labs

### 英文摘要

Virtual embryo modeling aims to reconstruct and predict cell-state dynamics, changes in cell population composition, and the morphogenesis of tissues and organs within a unified computational framework spanning molecular, cellular, tissue, and organ scales. Whereas virtual cell modeling primarily focuses on cellular molecular states and their responses to perturbations, virtual embryo modeling further investigates how cellular dynamics are coordinated within multicellular systems to shape tissue organization and organ development. This extension from cellular molecular prediction to multiscale modeling of multicellular systems offers broader opportunities for understanding complex biological processes, elucidating disease mechanisms, and predicting the effects of drugs on tissues and organs. In drug discovery and development, virtual embryos offer a promising avenue for investigating how drug-induced perturbations propagate across biological scales. By integrating human developmental atlases and drug exposure data, future virtual embryo models could identify drug-sensitive cell populations, susceptible tissues, and critical developmental windows, thereby informing drug screening, developmental toxicity assessment, and preclinical experimental design. However, the discrete and unpaired nature of developmental observations, coupled with the scarcity of perturbation data, poses substantial challenges to learning continuous developmental dynamics and generalizing to unseen biological conditions. Here, we introduce SCALER (Shared Conditional Architecture for Latent Evolution and Reconstruction), a unified generative framework for virtual embryos that integrates the modeling of embryonic development and responses to genetic perturbations across time, space, and biological scales. SCALER outperformed all baseline methods in aggregate across multiple prediction tasks and ranked first on the provisional leaderboard of the 2026 Virtual Embryo Challenge (VEC 2026). This work provides a methodological foundation for extending virtual cell modeling to the spatiotemporal dynamics of developing multicellular systems.

---

## 7. Systematic definition of position-dependent transcription factor function

bioRxiv · 预印本 · 2026-12-15 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统测定 TF 结合位点位置依赖的转录功能（空间语法），是直接的 sequence-to-function 数据，与增强子活性预测和调控序列建模高度相关。
- **任务与验证范围**：输入：68个人类TF结合位点与4个核心启动子元件，逐一置于123个核苷酸分辨率位置进行自主（单元件）功能测定；输出：各元件的位置依赖激活/抑制谱及TSS选择/起始模式。物种：人类。细胞体系：摘要提及跨细胞类型比较但未说明具体细胞类型与数量；验证范围限于人工构建的自主元件语境，未涉及天然增强子或染色质环境（摘要未说明）。
- **核心方法**：位置扫描式自主功能测定范式：将单个调控元件沿123个位置系统放置并测量转录输出，以核苷酸分辨率刻画每个元件的空间语法；具体检测平台摘要未说明（推测属大规模并行报告测定类）。
- **主要发现与证据**：每个结合位点均有特征性空间谱，多数位点兼具激活与抑制位置；在TF有活性的细胞中，其位点位置规则跨细胞类型基本保守；TATA与PSE施加严格的起始位置约束，而NRF1、ETS、p53等更灵活；TSS选择由元件定位、结合TF的空间容忍度与局部序列共同决定。证据规模：68个TF位点×123个位置，另加4个核心启动子元件。
- **可借鉴点（研究建议）**：可借鉴其系统位置扫描的扰动设计，为我的序列-功能模型构造位置/长度敏感性基准（如平移元件位置或改变侧翼长度后检验预测稳定性）——此为针对我研究的推测性建议，论文本身未做任何模型评估。
- **迁移边界**：原论文是人工自主元件在启动子/TSS语境下的实验测定，非计算建模；其跨细胞类型保守仅指TF位点的位置规则，不能外推为增强子活性跨细胞类型可预测，更不涉及预训练模型或padding效应；人工载体语境下的位置语法在天然增强子/染色质语境中未必成立，迁移时需自行验证。
- **阅读时核实**：位置扫描所依托的报告载体骨架（核心启动子背景）与检测平台是什么（摘要未说明），位置语法结论在多大程度上依赖该特定骨架而非普适规律？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.13.773684v1) · [DOI](https://doi.org/10.64898/2026.12.13.773684)

作者：Meyer, M. K., Olanrewaju, O. J., Chabot, B., Heinz, S., Chang, M., Benner, C., Duttke, S. H.
来源标注的末位/通讯作者：Sascha H. Duttke
机构：UC San Diego

### 英文摘要

Transcription factor (TF) binding sites are the key regulatory sequences in our genome. Intriguingly, most TFs can act as activators and repressors of transcription depending on the exact position of their binding site. Here, we systematically mapped the spatial grammar of human TF binding site function at nucleotide resolution by autonomously assaying 68 TF binding sites and four core promoter elements across 123 positions. We found each binding site had a characteristic spatial profile, most with both activating and repressing positions. Where the TF was active, the positional rules of its cognate binding site were largely conserved across cell types. Many autonomous binding sites potently directed transcription initiation, often in a dispersed initiation pattern. Initiation preference of every TF binding site was influenced by local initiator-like sequence preferences, although to varying degrees. Whereas TATA and PSE imposed highly constrained initiation registers, other sites like NRF1, ETS, and p53 supported greater positional flexibility. Thus, transcription start site selection reflects an interplay between TF binding-site positioning, spatial tolerance of the bound TF, and local DNA sequence. Together, these findings establish spatial grammar as a measurable property of individual TF binding sites that guides strength and selection of TSSs.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-13 00:00, 2026-12-16 00:00) UTC；抓取 arxiv 54/biorxiv 145/pubmed 52 → 粗筛 38 篇 → LLM 选中 7 篇；arXiv 独立窗口 [2026-12-13 00:00, 2026-12-16 00:00) UTC
