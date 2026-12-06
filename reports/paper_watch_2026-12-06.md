# Paper Scout 日报 2026-12-06

共推荐 **1** 篇论文。

## 1. GPA: Generative Population Annealing for Test-Time Sequence Design with Pretrained Generative Models

arXiv · 预印本 · 2026-12-02 · 相关性 8/10

- **为什么值得看**：直接涉及增强子/启动子序列设计，使用预训练DNA生成模型（离散扩散和自回归）在推理时进行功能序列优化，与enhancer design和sequence-to-function高度相关。
- **中文笔记**：生成未成功，请参考下方原始摘要。

[原文](https://arxiv.org/abs/2612.04555)

作者：Anirban Sarkar, Alejandra Duran, Peter K Koo
机构：当前 API 未提供机构信息

### 英文摘要

Oracle-guided biological sequence design must improve predicted function without moving outside the sequence distribution where the oracle is trustworthy. We introduce Generative Population Annealing (GPA), a test-time sampler for sequence design with a frozen generator and frozen oracle. GPA uses established annealed sequential Monte Carlo machinery in an outer loop over completed sequences. Effective sample size determines the reward increment, after which sequences are reweighted, systematically resampled, and mutated through a model-specific operation supplied by the frozen generator. The terminal population is retained for downstream selection. A reward-tilted prior provides the theoretical reference; practical variants modify the proposal or objective to trade activity, specificity, fidelity, and diversity. Across enhancer and promoter benchmarks, GPA scales to thousands of sequences and is competitive with inference-time samplers, gradient-based editors, tree-search diffusion, and reward-fine-tuned generators. The same inference loop is evaluated with masked discrete-diffusion and autoregressive DNA generators. Within a fixed inference configuration, varying the terminal reward temperature produces different activity-fidelity operating points without reward-specific generator fine-tuning. We characterize this trade-off together with the contributions of population search and downstream selection. Specialized baselines retain higher raw activity, accessibility, or diversity at their own operating points. Cross-oracle evaluation tests transfer to a held-out predictor, and a sequence-level audit finds shorter homopolymer runs than Ctrl-DNA in the HepG2 design pools (5.1 bp mean maximum run versus 20.9 bp). All validation remains computational.

---

中文笔记基于标题和摘要生成，未核验全文；研究建议不代表论文已验证的结论。相关性分数不是论文质量评分。

检索统计：窗口 [2026-12-03 00:00, 2026-12-06 00:00) UTC；抓取 arxiv 110/biorxiv 117/pubmed 37 → 粗筛 19 篇 → LLM 选中 1 篇；arXiv 独立窗口 [2026-11-27 00:00, 2026-12-06 00:00) UTC
