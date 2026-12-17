# Paper Scout 日报 2026-12-17

共推荐 **1** 篇论文。

## 1. Efficient modeling of chemical-induced transcriptional responses via ensemble learning.

Archives of toxicology · 期刊文献 · 2026-12-16 · 相关性 6/10

**研究关联：方法可借鉴**

- **为什么值得看**：预测化学扰动诱导的转录响应，并显式评估 chemical-split 与 cell-line-split 泛化，与我的跨细胞类型泛化问题和扰动响应预测兴趣直接呼应。
- **任务与验证范围**：输入为化合物（环境物质/药物）特征，输出为化学诱导的转录响应谱（差异基因表达预测）；物种与具体细胞系摘要未说明，属毒理基因组学多化学品、多细胞类型场景；验证覆盖随机划分、化合物划分与细胞系划分（即跨化学品与跨细胞系泛化），另含呼吸致敏物生物标志物识别与乳腺癌药物重定位两个案例研究。
- **核心方法**：基于 stacking 的集成学习框架（多基学习器加元学习器堆叠），作为复杂数据高效替代深度神经网络的建模方案。
- **主要发现与证据**：随机划分平均 Pearson 相关 0.67，前 50 个差异表达基因升至 0.802；在化合物划分与细胞系划分场景下较 SOTA 深度模型分别降低 MSE 至多 8.6% 与 55.0%，表明中小规模毒理数据下集成学习可优于深度学习，且跨细胞系泛化优势最显著。
- **可借鉴点（研究建议）**：对我的研究属推测性建议：在评估预训练基因组学模型预测增强子活性时，可将 stacking 集成纳入非预训练强基线对照，并借鉴其跨细胞系划分协议检验跨细胞类型泛化；此为迁移设想，论文未在序列任务上验证。
- **迁移边界**：原论文任务为化合物特征→全转录组响应，非 DNA 序列→增强子活性；其'集成优于深度学习'结论建立在毒理小数据、从头训练深度模型的对比上，未涉及利用大规模预训练的序列模型，故不能推断集成会优于预训练序列模型；跨细胞系泛化的结论也仅限化学响应预测，不等价于增强子活性跨细胞类型迁移已获证明。
- **阅读时核实**：需核实：所对比的 SOTA 深度学习基线是否为从头训练、且与集成模型使用相同的输入特征与数据划分——即性能优势是否真正来自模型范式而非特征工程或划分差异。

[原文](https://pubmed.ncbi.nlm.nih.gov/43193678/) · [DOI](https://doi.org/10.1007/s00204-026-04668-6)

作者：Yu-Wen Chiu, Chia-Chi Wang, Chun-Wei Tung
来源标注的末位/通讯作者：Chun-Wei Tung
机构：Institute of Biotechnology and Pharmaceutical Research, National Health Research Institutes, Miaoli County, 350, Taiwan

### 英文摘要

Transcriptional profiles in response to environmental substances and drugs provide valuable molecular insights for toxicogenomics-based safety assessment and drug discovery. However, generating experimental transcriptomic data across diverse chemicals and cell types remains extremely costly and time-consuming, making computational prediction approaches highly desirable. Although deep neural networks with various advanced architectures have been proposed for predicting compound-induced transcriptional responses, their advantage over conventional machine learning methods remains uncertain, particularly given the inherently limited scale of available data in the toxicology and biomedical domains. Furthermore, strong ensemble learning algorithms, which usually provide outstanding performance, have yet to be evaluated for this purpose. In this work, we address this gap by employing a stacking-based ensemble learning framework as a practical and data-efficient alternative to complex deep neural networks. The proposed model achieved an average Pearson correlation coefficient of 0.67 on random split tests, which further increased to 0.802 for the top 50 differentially expressed genes. Notably, it outperformed a state-of-the-art deep learning model, reducing MSE up to 8.6% and 55.0% in chemical-split and cell-line-split scenarios, respectively. Two case studies on identifying potential biomarkers of respiratory sensitizers and drug repurposing for breast cancer further validated the model's practical utility. Overall, these findings highlight the potential of this ensemble learning model as a powerful and scalable approach for large-scale toxicogenomic analysis and drug discovery.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-14 00:00, 2026-12-17 00:00) UTC；抓取 arxiv 58/biorxiv 187/pubmed 65 → 粗筛 33 篇 → LLM 选中 1 篇；arXiv 独立窗口 [2026-12-14 00:00, 2026-12-17 00:00) UTC
