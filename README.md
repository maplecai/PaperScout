# PaperScout — 个性化科研论文推荐器

每天自动抓取 PubMed / arXiv / bioRxiv 最新论文，用 LLM 根据你的 research profile 做相关性筛选，推送最相关的 Top N 篇。运行在 GitHub Actions 上，不依赖本地电脑开机。

## 流程

```
PubMed / bioRxiv / arXiv（过去 3 天；arXiv 故障后按记录补抓）
  → DOI/PMID/arXiv ID 去重（含历史去重）
  → 关键词 + 作者名粗筛（省 LLM token）
  → LLM 批量相关性打分
  → 分数 ≥ 6/10 且优先级符合配置，最多选 10 篇
  → 中文总结
  → Email 日报（标题 "Paper Scout 日报 2026-09-01"，含英文摘要）
  → 更新 state.json
```

## 快速开始

### 0. 本地 Python 环境（Windows / Linux）

使用 Python 3.13，与 GitHub Actions 一致。在项目根目录执行：

```text
conda env list
# 仅当 paper_scout 环境不存在时创建
conda create -n paper_scout python=3.13 pip -y
conda run -n paper_scout python -m pip install -r requirements.txt
```

Windows PowerShell 启动（按实际位置修改项目路径）：

```powershell
Set-Location C:\Users\maple\projects\paper_scout
conda run --no-capture-output -n paper_scout python -X utf8 main.py --dry-run
```

Linux / WSL Bash 启动：

```bash
cd /path/to/paper_scout
conda run --no-capture-output -n paper_scout python -X utf8 main.py --dry-run
```

`conda run` 无需先激活环境；`-X utf8` 保证 Windows 重定向输出时中文日志也使用 UTF-8。
配置、状态和报告路径相对于当前工作目录，因此请先进入项目根目录。
Windows 和 WSL 的 Conda 环境各自独立，不能直接复制环境目录共用。

### 1. 配置科研兴趣

编辑 `config.yaml`。最关键的两个部分：

- `profile`：`core_topics`、`active_projects`（含 `keywords`）、`research_interests`、`negative_topics`
- `tracked_authors`：作者命中 = 强信号

### 2. 设置 LLM

走 OpenAI 兼容接口（GLM/DeepSeek/OpenAI 均可）。在项目根目录的 `.env` 中设置（Windows / Linux 通用）：

```dotenv
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_API_KEY=your_key
OPENAI_MODEL=gpt-6.2-sol
```

本地首次配置可复制 `.env.example` 为 `.env`。Actions 在 daily.yml 指定 OpenAI 地址和模型，从独立的仓库 Secret `OPENAI_PLATFORM_API_KEY` 读取 OpenAI 密钥，避免复用旧服务的凭据。

### 3. 本地测试

以下命令在已激活的 `paper_scout` 环境中执行（`conda activate paper_scout`），也可以使用上面的 `conda run` 前缀。

```bash
# 只检查命令行入口，不访问网络
python -X utf8 main.py --help

# 离线回归测试
python -X utf8 -m unittest discover -s tests

# 只抓取 + 粗筛，不调 LLM、不推送
python -X utf8 main.py --dry-run

# 完整流程但不推送（日报仍写入 reports/）
python -X utf8 main.py --no-notify

# 推送已有日报（不重新抓取/调 LLM，可用于测试推送通道）
python -X utf8 main.py --test-notify

# 仅发送某一天已归档的日报（不重新检索）
python -X utf8 main.py --test-notify --date 2026-10-04

# 回填指定日期
python -X utf8 main.py --date 2026-09-03
```

### 4. 可选：PubMed 提速

申请 NCBI API key 以提升限频（10 req/s vs 3 req/s）：https://www.ncbi.nlm.nih.gov/account/settings/

在 `.env` 中添加：

```dotenv
NCBI_API_KEY=your_key
```

### 5. 推送配置

**Email（SMTP）**：
在 `.env` 中添加：
```dotenv
SMTP_HOST=smtp.qq.com
SMTP_PORT=465
SMTP_USER=you@qq.com
SMTP_PASSWORD=应用专用密码
EMAIL_TO=you@example.com
```

仅发送邮件，已停止微信推送。无符合条件的论文时也会归档并发送说明邮件。使用 `--no-notify` 时仅归档，不发送。SMTP 发送失败会让运行返回非零状态。

### 6. GitHub Actions

在 Settings → Secrets and variables → Actions 配置 `OPENAI_PLATFORM_API_KEY`、邮件和可选的 NCBI 密钥。

Workflow 使用 Ubuntu + Python 3.13，通过同一份 `requirements.txt` 安装依赖，无需 Conda。计划每天北京时间 06:00（前一天 UTC 22:00）运行。定时任务以北京日期 D 作为 `--end-date`，三源查询窗口为 UTC [D-3, D)。执行时尚未发布的记录可在后续重叠窗口中补取；arXiv 当天指数退避仍失败时保留最早补抓日期，下次扩大窗口补抓，不额外固定回看 7 天。三源均完整翻页；PubMed 超过 10000 条时按日期拆分，无法完整取得数据时明确报错。抓取异常也会显示在邮件中。也支持手动触发（Actions → PaperScout → Run workflow）。日报和 state.json 自动 commit 回仓库。

本地无法连接 SMTP 时，可在手动触发的 `report_dates` 中填入已归档的日期（逗号分隔），由 Actions 仅发送这些日报，不重复抓取或打分。`dry_run=true` 时不会发送。

**注意**：GitHub Actions cron 可能延迟 5-30 分钟（免费 tier 高峰期更长）。这不影响论文覆盖（窗口锚定了），只影响收到消息的时间。

## 日报格式

保持逐篇阅读，不添加顶部总览或阅读清单。每篇依次展示：英文标题、来源与预印本/期刊文献标识、日期和相关性分数、研究关联类型、推荐理由、任务与验证范围、方法、主要发现与证据、可借鉴点、迁移边界、阅读时待核实问题、原文/DOI 和摘要提供的资源链接、作者机构、该篇英文摘要。

中文笔记基于完整摘要生成，未核验全文；摘要未说明的内容应明确标注，迁移建议与论文已证明的结论分开。资源链接只从摘要提取，不保证可访问。相关性分数不代表论文质量。

邮件采用白底、单列 HTML，正确渲染加粗、列表和链接，不依赖折叠交互；检索统计放在末尾。Markdown 和 JSON 同时归档，新的 JSON 保留原始摘要，便于重新排版。

## 成本

按日志中的输入和输出 token 数及模型单价估算费用。
- 关键词粗筛砍掉大部分无关论文
- LLM 批量评分（每批 10 篇，候选上限 100）
- 只对最终 Top 论文做详细中文总结
- abstract 截断 1500 字

## 调优

当前粗筛阈值为 0.2（0–1 分），LLM 细筛阈值为 6/10（相当于 0.6）。优先级 P0/P1/P2 都必须达到分数线，EXCLUDE 始终排除。全部 LLM 评分失败会让运行失败，不会伪装成“无推荐”。

- 无关论文太多 → 提高 `ranking.selection.min_score` 或在 `negative_topics` 加词
- 漏掉相关论文 → 降低 `keyword_prefilter_threshold` 或在 `research_interests` 加词
- 想换 LLM → 只改环境变量，代码不变

## 项目结构

```
├── config.yaml          # 你的科研画像（最重要）
├── fetch.py             # 三源抓取 + 去重
├── rank.py              # 关键词粗筛 + LLM 批量评分 + Top 选择
├── summarize.py         # 对 Top 论文逐篇生成中文总结
├── notify.py            # 日报生成 + Email 推送
├── llm.py               # LLM 客户端封装
├── main.py              # 主入口
├── state.json           # 去重记录 + 运行历史
└── reports/             # {date}.md / {date}.json
```
