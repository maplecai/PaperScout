# Paper Scout 日报 2026-12-04

共推荐 **2** 篇论文。

## 1. Predicting T Cell Function Beyond the Transcriptome

bioRxiv · 预印本 · 2026-12-03 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：该研究构建了功能扰动数据库并使用Transformer预测基因扰动后的细胞功能，与我的单细胞扰动和虚拟细胞研究兴趣相关。
- **任务与验证范围**：输入：基因扰动与实验设置上下文 → 输出：细胞功能效应（增殖、持久性、蛋白分泌等）；研究物种/细胞体系：摘要未说明物种，细胞体系为T细胞；验证范围：跨未见过的筛选和独立研究，摘要未明确说明是否跨细胞类型。
- **核心方法**：基于上下文感知的Transformer扩展表格基础模型，利用大规模扰动筛选数据库进行迁移学习以预测基因扰动的功能效应。
- **主要发现与证据**：构建了包含1,237,673个基因水平测量的TFuncDB，并训练了FuncMap模型；该模型在未见筛选和独立研究中优于现有方法，在体内T细胞全基因组筛选留出评估中，将57%的确认富集命中排在前10%，38%排在前1%。
- **可借鉴点（研究建议）**：FuncMap利用上下文感知机制实现跨实验设置的泛化，这启发我在增强子活性预测中可考虑引入细胞类型或实验上下文的嵌入，以提升跨细胞类型的泛化能力。
- **迁移边界**：原论文处理的是表格形式的基因扰动数据，而我的研究处理的是DNA序列到增强子活性的映射，且关注预训练模型的padding影响；FuncMap的跨实验设置泛化不能直接等同于跨细胞类型或跨序列长度的泛化能力，迁移时需注意模态差异。
- **阅读时核实**：FuncMap作为扩展表格基础模型的Transformer，其上下文感知机制具体是如何编码不同实验设置（如不同细胞状态或筛选条件）的？

[原文](https://www.biorxiv.org/content/10.64898/2026.12.02.770971v1) · [DOI](https://doi.org/10.64898/2026.12.02.770971)

作者：Mao, Y., Dann, E., Zou, J. et al. (11 authors)
来源标注的末位/通讯作者：James Zou
机构：Stanford University

### 英文摘要

Engineering cells for therapeutic applications requires predicting how genetic perturbations alter cellular function, such as cell proliferation, persistence and protein secretion. However, existing predictive cell models primarily focus on transcriptional responses, leaving functional outcomes largely unexplored. Here, we show how knowledge accumulated across perturbation screens can inform functional predictions in new experimental contexts. We developed AI agents to construct TFuncDB, a comprehensive atlas of 1,237,673 gene-level measurements spanning 181 assays curated from 38 publications. Building on this rich resource, we introduce FuncMap, a context-aware transformer that extends tabular foundation models to predict functional effects of genetic perturbations across experimental settings. FuncMap outperforms existing methods on unseen screens and independent studies, demonstrating its ability to generalize across biological contexts. Moreover, in held-out evaluations of genome-wide in vivo T cell screens, FuncMap ranked 57% of confirmed enriched hits in the top 10% of genome-wide predictions and 38% in the top 1%. Together, TFuncDB and FuncMap establish a framework for translating accumulated functional perturbation data into predictions of cellular phenotypes.

---

## 2. Sparse Perturbation-guided Inference for Dynamic Reconstruction of Cyclic Regulatory Networks from Single-Cell Data

bioRxiv · 预印本 · 2026-12-03 · 相关性 6/10

**研究关联：研究兴趣拓展**

- **为什么值得看**：该研究开发了从单细胞扰动数据中重建基因调控网络的计算框架，与我的单细胞扰动研究兴趣相关。
- **任务与验证范围**：输入：单细胞扰动及未扰动数据 → 输出：大规模循环基因调控网络及扰动响应预测；研究物种/细胞体系：摘要未说明；验证范围：合成数据与多种生物扰动数据集，涵盖疾病与上下文特异性反馈程序，摘要未明确说明是否跨细胞类型。
- **核心方法**：结合拓扑引导的局部到全局因果推断与非线性随机动力学模型，从稀疏扰动证据中重建循环调控网络。
- **主要发现与证据**：SPIDER能恢复远超直接扰动覆盖范围的调控结构，揭示疾病和上下文特异性的反馈程序，并支持对未测试扰动响应的预测。
- **可借鉴点（研究建议）**：无明显直接启发
- **迁移边界**：原论文处理单细胞转录组数据以推断基因间因果调控网络，而我的任务基于DNA序列预测增强子活性及评估模型padding，数据模态（单细胞表达vs DNA序列）和任务目标（网络推断vs序列到功能预测）存在本质差异，其因果推断方法无法直接迁移。
- **阅读时核实**：摘要提及的非线性和随机动力学模型具体是何种形式？它们如何处理单细胞数据固有的稀疏性和dropout问题以解决循环调控关系？

[原文](https://www.biorxiv.org/content/10.64898/2026.11.25.769320v1) · [DOI](https://doi.org/10.64898/2026.11.25.769320)

作者：Lu, H., Zhou, X., Li, H. et al. (12 authors)
来源标注的末位/通讯作者：Huiyan Sun None
机构：Jilin University

### 英文摘要

Perturbation experiments provide direct causal evidence for reconstructing gene regulatory networks from single-cell data, but their limited coverage typically spans only a fraction of the regulatory system, constraining large-scale cyclic network reconstruction. Here we develop SPIDER (Sparse Perturbation-guided Inference for Dynamic Reconstruction), a computational framework that addresses sparse global perturbation coverage through topology-guided local-to-global causal inference. SPIDER leverages regulatory structures learned from unperturbed cells to define locally identifiable causal spaces, where concentrated perturbation evidence supports reliable inference and complementary nonlinear and stochastic dynamical models resolve cyclic regulatory relationships. The resulting local causal graphs are progressively integrated into larger global regulatory networks. Across synthetic and diverse biological perturbation datasets, SPIDER improves cyclic network reconstruction, recovers regulatory architectures substantially beyond direct perturbation coverage, reveals disease- and context-specific feedback programs associated with cellular state transitions, and supports in silico prediction of withheld perturbation responses. SPIDER provides a general strategy for reconstructing large scale cyclic regulatory architectures from sparse perturbational evidence.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-01 00:00, 2026-12-04 00:00) UTC；抓取 arxiv 110/biorxiv 201/pubmed 357 → 粗筛 50 篇 → LLM 选中 2 篇；arXiv 独立窗口 [2026-11-27 00:00, 2026-12-04 00:00) UTC
