# Paper Scout 日报 2026-12-27

共推荐 **1** 篇论文。

## 1. SpliceVarMech: A causal generative framework for mechanistic interpretation of non-canonical splicing variants

bioRxiv · 预印本 · 2026-12-26 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：从 DNA 序列预测非经典剪接变异的剪接结果，属于 sequence-to-function 的调控变异效应预测，与我关注的 AlphaGenome/Enformer 一脉相承的问题空间。
- **任务与验证范围**：输入：野生型与突变型DNA序列（剪接位点邻近区，非经典剪接变异）；输出：候选剪接结果（条件离散扩散生成）、后验破坏概率及95%可信区间、剪接机制解释与序列归因图。体系：人类临床基因（男性不育基因金标准队列、BRCA1饱和基因组编辑数据）。验证范围：31个变异的贝叶斯留一交叉验证、16个工具基准对比、54个变异的微调贡献评估、203个BRCA1 held-out变异的跨域评估；跨细胞类型验证摘要未说明（评估均在变异层面，未涉及细胞类型体系）。
- **核心方法**：因果生成式框架：双流编码器对比野生型/突变序列，条件离散序列扩散生成候选剪接结果，再经贝叶斯因果推断输出后验破坏概率（95%可信区间）与序列归因图。
- **主要发现与证据**：在31个实验验证的男性不育基因变异上，贝叶斯留一交叉验证AUC为1.000，16个基准工具中最优的SpliceAI仅0.619（其可打分的30个变异）；消融实验显示移除任一组件均降低判别力；在BRCA1饱和编辑数据上微调后，203个held-out变异的判别力由0.722升至0.840（无需修改架构）。
- **可借鉴点（研究建议）**：其'成对序列对比编码+生成式候选结果采样+贝叶斯不确定度量化+归因图'的流程，或可迁移到增强子变异效应预测（如对参考/变异增强子序列做对比建模并输出活性变化后验区间）——此为我的推测性借鉴，论文未在增强子任务上验证。
- **迁移边界**：原任务是剪接变异的机制解释（局部序列、变异级判别），与我的增强子活性预测（调控区域、常为细胞类型特异的序列到功能任务）在标签性质与输出空间上不同；其跨域微调（0.722→0.840）仅在剪接解释框架内跨基因/疾病情境成立，不能当作跨任务或跨细胞类型泛化的证据；摘要未涉及预训练模型padding问题；且AUC=1.000基于31个变异的小队列，外部泛化未证明。
- **阅读时核实**：AUC=1.000来自仅31个变异的留一交叉验证——需核实金标准队列的构建方式、是否存在与训练先验的信息泄漏或选择偏倚，以及该性能在更大独立队列上能否复现。

[原文](https://www.biorxiv.org/content/10.64898/2026.11.19.767866v1) · [DOI](https://doi.org/10.64898/2026.11.19.767866)

作者：Zein, M., Hassanien, A. E.
来源标注的末位/通讯作者：Moustafa Zein Sr.
机构：Cairo University

### 英文摘要

Background: Non-canonical splicing variants occur beyond the conserved dinucleotides flanking splice junctions and are difficult to interpret because disruption scores alone do not explain splice outcomes or quantify uncertainty. Methods: We developed SpliceVarMech, a causal generative framework in which a dual-stream encoder compares the wild-type and mutant sequences and conditional discrete sequence diffusion generates candidate splice outcomes. We then apply Bayesian causal inference to estimate posterior disruption probabilities with 95% credible intervals. The framework reports the predicted splice mechanism together with sequence attribution maps. Results: On a gold-standard cohort of experimentally validated variants from male infertility genes, Bayesian leave-one-out cross-validation on 31 variants yielded an area under the receiver operating characteristic curve of 1.000. We benchmarked 16 individual splice prediction tools on the same cohort, where the highest-performing tool, SpliceAI, achieved 0.619 on its 30 scored variants. Ablation experiments showed that removing individual components reduced discrimination, and a separate evaluation on 54 variants supported the contribution of fine-tuning. In a cross-domain assessment, fine-tuning on BRCA1 saturation genome editing data increased discrimination from 0.722 to 0.840 on 203 held-out variants without architectural modification. Conclusions: SpliceVarMech offers a mechanistic basis for interpreting non-canonical variants and formulating testable hypotheses about their biological consequences. The findings support disease-specific adaptation of the framework for variant analysis across distinct clinical contexts.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-24 00:00, 2026-12-27 00:00) UTC；抓取 arxiv 12/biorxiv 30/pubmed 25 → 粗筛 7 篇 → LLM 选中 1 篇；arXiv 独立窗口 [2026-12-24 00:00, 2026-12-27 00:00) UTC
