# Paper Scout 日报 2026-12-14

共推荐 **2** 篇论文。

## 1. Orthogonal Memory Routing Preserves Long-range Regulatory Signals in DNA Sequence Models

bioRxiv · 预印本 · 2026-12-13 · 相关性 8/10

**研究关联：方法可借鉴**

- **为什么值得看**：直接研究 DNA 序列模型中长程调控信号（远端增强子、增强子-靶基因链接）的保持问题，属于基因组基础模型与 sequence-to-function 的核心议题。
- **任务与验证范围**：输入长 DNA 序列窗口（可扩至 Mb 级）→ 输出远端变异效应解释与增强子-靶基因连接；物种摘要未明说（eQTL 与免疫/心血管队列暗示人类），细胞体系涉及多细胞 CRISPRi 筛选与两类疾病队列，具体细胞类型摘要未说明；验证覆盖留出 eQTL、多细胞 CRISPRi、免疫与心血管队列，并迁移至线性注意力架构与非基因组召回任务；存在跨细胞类型验证（多细胞 CRISPRi），但细胞类型是否为留出摘要未说明。
- **核心方法**：自监督循环基因组模型中的正交记忆路由（OrthoDNA）：将调控、绝缘体与背景三类状态更新约束到相互正交的记忆子空间并配无门控启动子读出，在同等写入预算下避免共享状态方向上的更新互相覆盖。
- **主要发现与证据**：在最高 10 亿参数规模下，单碱基扰动信号可跨数百 kb 保留、窗口扩大时上下文稀释被抑制；在留出 eQTL、多细胞 CRISPRi 与免疫/心血管队列上改善远端变异解释，并能越过更近的旁观基因将增强子连接到靶基因；单 GPU 线性扩展至 Mb 级窗口。摘要未给出具体性能数值与基线对比数字。
- **可借鉴点（研究建议）**：（对本研究而言的推测，非论文结论）其以单碱基扰动随距离衰减作为信号保留度的诊断手段、以及'背景更新稀释覆盖远端信号'的机制视角，或可改造为量化 padding 等中性填充序列对预训练模型读出影响的实验范式；论文本身未涉及 padding。
- **迁移边界**：原论文处理的是基因组上下文内的长程增强子-启动子连接与循环记忆架构设计；我的游离型增强子活性预测本质上是上下文无关任务（游离型测定本身剥离基因组语境），且 padding 评估针对预训练模型的输入处理而非记忆子空间机制，正交路由不直接迁移；其多细胞 CRISPRi 结果是 OrthoDNA 自身的验证，不能视为对跨细胞类型增强子活性预测方法的已证明泛化。
- **阅读时核实**：多细胞 CRISPRi 评估中细胞类型是否为留出（而非仅留出基因座或变异），且模型是否为纯 DNA 序列输入、不含细胞类型条件信息——这决定其跨细胞类型结论对我课题的可参考程度。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.08.772424v1) · [DOI](https://doi.org/10.64898/2026.12.08.772424)

作者：Xu, B. C., Zhu, H., Kim, M. S.
来源标注的末位/通讯作者：Min Seo Kim
机构：Massachusetts General Hospital

### 英文摘要

Long sequence contexts benefit genomic models only if regulatory signals survive across intervening DNA. Yet in self-supervised recurrent models, pervasive background updates align along shared state directions, overwriting distal enhancer signals even as model scale increases. Here we introduce orthogonal memory routing (OrthoDNA), which isolates regulatory, insulator and background updates into mutually orthogonal memory subspaces paired with un-gated promoter readout at a matched write budget. Across scales up to one billion parameters, OrthoDNA preserves single-base perturbations across hundreds of kilobases, prevents context dilution as windows expand, and transfers to linear-attention and non-genomic recall tasks. Across held-out eQTLs, multi-cell CRISPRi screens, and immune and cardiovascular cohorts, OrthoDNA improves distal variant interpretation and links enhancers to target genes past closer bystanders. Scaling linearly to megabase windows on one GPU, OrthoDNA provides a compact, label-efficient complement to large multi-omics transformers.

---

## 2. Devo: A spatiotemporal world model of cell state across development and disease

bioRxiv · 预印本 · 2026-12-13 · 相关性 7/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：基于流匹配的细胞状态生成式世界模型，预测基因敲除、形态素组合等扰动响应，直接命中我的 virtual cell 与单细胞扰动研究兴趣。
- **任务与验证范围**：输入：横断面单细胞测量数据（含扰动条件，部分场景加入空间上下文；摘要未说明具体测序模态，推测以转录组为主）→ 输出：细胞状态间的条件转移与长时程轨迹预测（发育期基因表达变化、组织缺陷、区域差异等）。体系：斑马鱼、小鼠、人胚胎发育共176万细胞，另涉及小鼠脑衰老、肺癌进展、人自闭症类器官。验证覆盖跨物种（人→鼠）与多系统扰动场景；跨细胞类型泛化摘要未说明——其验证维度是时间转移与扰动响应，而非细胞类型间的序列任务泛化。
- **核心方法**：生成式条件流匹配模型：从横断面单细胞数据学习细胞状态间的条件转移分布，并将单步转移迭代组合成长时程预测，可融合空间上下文。
- **主要发现与证据**：在发育期基因表达变化预测上优于线性外推与现有单细胞模型；单步预测精度在连续18个发育转移中基本保持，而对比方法随转移步数累积逐步退化；在基因敲除组织缺陷、未测试形态发生素组合的非线性响应、跨物种自闭症扰动恢复小鼠皮层分化延迟等场景得到验证（摘要未给出具体量化指标与基线名称）。
- **可借鉴点（研究建议）**：可借鉴其'量化误差随组合步数累积'的系统性评测设计，用于检验预训练基因组学模型在 padding 长度梯度下的性能退化模式——此为对我研究的推测性建议，论文本身未涉及序列或增强子任务。
- **迁移边界**：Devo 在单细胞表达状态空间中做时间轨迹生成，与我的 DNA 序列→增强子活性任务在输入表示、输出目标与建模范式（生成式轨迹 vs. 判别式序列回归）上均不同；其跨物种与跨系统泛化结论仅在其自身任务内成立，不能外推为该框架可迁移至序列建模或 padding 问题；其'跨细胞状态转移'也不等同于跨细胞类型的增强子活性泛化，且论文未涉及预训练序列模型。
- **阅读时核实**：从横断面（无真实时间序列）的单细胞数据中，有向的'发育转移步'与条件变量是如何定义和监督的（如伪时间排序还是相邻阶段配对）——这直接决定其18步长程组合预测可信度的根基。

[原文](https://www.biorxiv.org/content/10.64898/2026.12.13.773672v1) · [DOI](https://doi.org/10.64898/2026.12.13.773672)

作者：He, S., Cui, Y., Alameri, A. et al. (16 authors)
来源标注的末位/通讯作者：Jingtian Zhou
机构：Arc Institute, Palo Alto, CA 94304, USA

### 英文摘要

Cellular states change over time through the interplay of intracellular regulation, cell-cell interactions, and environmental cues. Predicting these changes requires models capable of simulating cellular trajectories over extended time horizons while accounting for changes in both cellular state and external conditions. Here we introduce Devo, a generative conditional flow-matching model that learns conditional transitions between cell states from cross-sectional single-cell measurements and composes them into long-horizon predictions. Trained on 1.76 million cells spanning zebrafish, mouse, and human embryogenesis, Devo outperforms linear extrapolation and existing single-cell models in predicting developmental changes in gene expression. Devo further retains most of its single-step predictive accuracy across up to 18 successive developmental transitions, whereas competing methods progressively lose accuracy as the transitions accumulate. Across diverse biological systems, we demonstrate that Devo predicts tissue defects following genetic knockout, captures nonlinear responses to previously untested morphogen combinations, and recovers delayed cortical differentiation in mice from autism-associated perturbations measured in human organoids. Incorporating spatial context further enables prediction of regional differences in brain aging in mice and transcriptional changes accompanying lung cancer progression. Together, these results establish a unified framework that extends single-cell modeling from predicting the molecular consequences of perturbations to forecasting the biological trajectories they produce.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-11 00:00, 2026-12-14 00:00) UTC；抓取 arxiv 18/biorxiv 75/pubmed 33 → 粗筛 15 篇 → LLM 选中 2 篇；arXiv 独立窗口 [2026-12-11 00:00, 2026-12-14 00:00) UTC
