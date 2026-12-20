# Paper Scout 日报 2026-12-20

共推荐 **1** 篇论文。

## 1. Towards Principled Evaluation of Single-Cell Perturbation Prediction Models

bioRxiv · 预印本 · 2026-12-18 · 相关性 7/10

**研究关联：方法可借鉴**

- **为什么值得看**：系统评估单细胞扰动预测（virtual cell）模型的评测协议与基准结论稳定性，直接命中我对 virtual cell 和 single-cell perturbation 的研究兴趣，且与我评估基础模型方法的思路同构。
- **任务与验证范围**：输入：312 篇单细胞扰动预测研究的评估协议（经分类学标注）及其中 124 个复现协议；输出：评估协议分类学（表示/度量/报告三维度）、Perturbation Evaluation Atlas 交互式资源、scPertEval 模块化 Python 框架，以及协议选择影响基准排名的实证证据。研究对象为单细胞扰动预测（虚拟细胞）模型；物种与具体细胞体系摘要未说明；验证范围为三个预测任务内的协议对比，是否跨细胞类型摘要未说明。
- **核心方法**：基准评估方法学（元评估）研究：将模型评估分解为表示、度量、报告三类显式选择以构成协议分类学，并以模块化框架 scPertEval 系统复现文献评估协议、量化协议选择对模型排名的影响。
- **主要发现与证据**：对 312 篇研究的标注显示评估协议高度碎片化：80% 的协议仅出现于单一研究，最常见协议也仅被 12% 的研究采用；在三个预测任务上复现 124 个文献协议后发现，基因选择、单细胞与 pseudobulk 比较等协议选择会改变基准结论——每个任务有 7–10 个不同模型排名第一。
- **可借鉴点（研究建议）**：推测性建议（非论文已证结论）：我在评估增强子活性预测模型或 padding 影响时，可显式声明并固定评估协议要素（评估区域/基因选择、逐细胞类型 vs 聚合表示、度量与报告方式），并主动检验结论对协议选择的稳健性，例如 padding 影响的结论是否随度量或区域选择而翻转。
- **迁移边界**：原论文任务是单细胞转录扰动响应预测模型的评估方法学，与我的 DNA 序列→增强子活性/虚拟表观遗传特征及预训练模型 padding 评估属不同任务；可迁移的仅是评估协议分类学与协议敏感性检验的方法学思路。其“协议选择翻转排名”的结论仅在扰动预测三任务上实证，未涉及序列输入、padding 或增强子任务，也未证明跨任务或跨细胞类型泛化，不能当作序列-功能基准的既定事实。
- **阅读时核实**：需核实：'每任务 7–10 个模型登顶'的排名翻转是否控制了训练随机性（多种子重复、数据划分方差或显著性检验），即排名不稳定能否归因于评估协议选择本身而非运行噪声。

[原文](https://www.biorxiv.org/content/10.64898/2026.07.23.740433v1) · [DOI](https://doi.org/10.64898/2026.07.23.740433)

作者：Schäfer, P. S. L., Reid, K., Boldyga, Z., Aksu, E. D., Hakem, H., Saez-Rodriguez, J.
来源标注的末位/通讯作者：Philipp Sven Lars Schäfer
机构：Heidelberg University Hospital

### 英文摘要

Emerging virtual cell models aim to predict transcriptional responses to unmeasured perturbations, promising to accelerate biological discovery. However, there is no consensus on how to evaluate these models, leading to inconsistent conclusions about model performance and leaving researchers without clear guidance for further development. To help build consensus, we developed a taxonomy that decomposes model evaluation into explicit representation, metric, and reporting choices, defining evaluation protocols that can be systematically compared. We used the taxonomy to annotate protocols reported in 312 studies, revealing striking diversity: 80% of protocols appear in only one study, and the most common protocol is used in only 12% of studies. To let researchers explore how the field evaluates models, we built the Perturbation Evaluation Atlas, an interactive web resource hosting the taxonomy and curated protocol catalog. We additionally provide scPertEval, a modular Python framework for constructing evaluation protocols. Using scPertEval to evaluate 124 recurring literature protocols across three prediction tasks, we found that these protocol differences alter benchmark conclusions: between seven and ten models rank first per task, depending on choices such as gene selection and single-cell versus pseudobulk comparison. Finally, we propose criteria for designing and assessing protocols against specific benchmarking goals. Together, the taxonomy, protocol catalog, and software framework provide a foundation for building community consensus towards principled evaluation.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-17 00:00, 2026-12-20 00:00) UTC；抓取 arxiv 16/biorxiv 111/pubmed 30 → 粗筛 8 篇 → LLM 选中 1 篇；arXiv 独立窗口 [2026-12-17 00:00, 2026-12-20 00:00) UTC
