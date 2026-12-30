# PaperScout — Agent 参考文档

## 项目概述

PaperScout 是一个个性化的日更论文推荐系统。每天从 PubMed、arXiv、bioRxiv 三个数据源抓取最新论文，经过关键词粗筛和 LLM 相关性打分，只推送与你 research profile 最相关的 Top N 篇，附带中文总结笔记。跑在 GitHub Actions 上，按模型单价与日志中的 token 用量估算费用。

## 架构

```
config.yaml          科研画像 + 数据源/筛选/推送参数（唯一事实来源）
main.py              主编排器：抓取 → 去重 → 粗筛 → LLM → Top → 总结 → 日报 → 推送 → state
fetch.py             三源独立抓取 + 跨源 DOI 合并去重。单个源失败不影响其它两个
rank.py              关键词加权粗筛 + LLM 批量打分 + 动态阈值 Top 选择
summarize.py         对入选论文逐篇生成中文总结（任务范围、方法、证据、可借鉴点及迁移边界）
notify.py            Markdown 日报渲染 + Email (SMTP) 推送
llm.py               OpenAI 兼容 LLM 客户端。纯 requests，无 SDK。429/5xx 指数退避重试，4xx 直接抛
state.json           去重 dict（120 天滚动清理）+ 运行历史
```

## 核心设计决策

### 去重：三层防线

1. **抓取时跨源合并** — 按 DOI 跨源合并，优先级 pubmed > arxiv > biorxiv。合并时把 PubMed 侧未记录的 arxiv_id/pmid 补到保留的那篇上
2. **state.json 多键标记** — 每篇论文存全部已知标识符：`pubmed:ID`、`doi:DOI`、`pmid:ID`、`arxiv_id:ID`。同一个论文换一套 ID 系统出现也会被 `filter_seen` 挡掉
3. **seen 标记在推送之前落盘** — `mark_seen + save_state` 在 push 前面执行。推送阶段崩了（比如 SMTP 超时），明天也不会把同一篇论文重新推荐出来。例外：LLM 调用失败的论文（`_rank._failed=True`）不会被标记 seen，下次运行时重新送 LLM 评估，防止因网络抖动永久漏掉论文

### LLM 失败容错

- 批次失败 → 该批所有论文填入 `_placeholder_rank`（priority=EXCLUDE，`_failed=True`），不阻塞后续批次
- 总结失败 → 单篇回退空 dict，不影响其它入选论文的总结
- 以上两种情况都不写 seen，下次运行重试

### 仅发送 Email

- `build_report_md` 返回的同一份 Markdown 用于归档和 Email 发送。
- 微信推送代码已移除，Actions 不再注入 `SC_SENDKEY`。
- 无符合条件的论文时也归档 Markdown/JSON，并发送说明邮件；`--no-notify` 只归档。
- 邮件发送失败返回非零退出状态。SMTP 接受邮件不等于收件箱已送达。
- 全部 LLM 评分失败时返回非零退出状态，不发送“无推荐”通知，也不更新 seen；可保存 arXiv 补抓起点元数据。

### 检索窗口锚定（`--end-date`）

三源正常运行：`--end-date D`（不含 D 当天）→ 检索窗口 `[D-3 0:00, D 0:00)`，严格 72 小时，覆盖日期为 D-3、D-2、D-1。日报记为该边界日 D。

| 数据源 | 底层机制 | 为什么不受 cron 延迟影响 |
|---|---|---|
| PubMed | PDAT 按日期（非时间戳） | `PDAT [D-3 : D-1]`，三整天 |
| bioRxiv | API 按 posted date | `/{D-3}/{D-1}/`，三整天 |
| arXiv | submittedDate 服务端过滤 + 精确时间戳校验 | 默认 `[D-3, D)`；故障后从持久化补抓起点开始 |

定时触发命令：`python main.py --end-date $(TZ=Asia/Shanghai date +%F)` （北京时间 06:00，前一天 UTC 22:00）

手动触发（workflow_dispatch）时不加 `--end-date`，以实际运行时刻为终点的自然窗口。

### lookback 为什么是 3 天

基于实测数字：

- PubMed：PDAT 索引延迟 < 1 天（逐日 esearch count 验证：昨天 57 篇、前天 49 篇均满额）
- bioRxiv：API 延迟 ~0–1 天（完整翻页 1491 篇验证，今天 posted 的论文已经在返回）
- arXiv：最坏 ~2.3 天（周五 14:00 ET 后提交 → 周日 20:00 ET 发布）

三个源默认均使用配置的 3 天窗口。arXiv 不再额外固定回看 7 天，而以 state.arxiv_retry_from 保存失败或候选积压的最早起点；完整抓取及评分完成后清除。重叠结果由 state 去重。--date 回填独立于正常补抓进度。

### 通讯作者 = 最后一位作者

PubMed XML 解析时，对每个 Author 结点都检查是否有 `AffiliationInfo`。用覆盖赋值取最后一位带单位的作者。如果真实通讯作者（最后一位）在 XML 里没挂单位，回退到前一位带单位的（名字与单位保持配对）。

arXiv 读取作者节点下可选的 `arxiv:affiliation`，保留最后一位带机构信息的作者及全部对应机构，不推断通讯身份；API 缺失机构时在邮件中明确提示。bioRxiv 走 `author_corresponding` 字段。

### 作者显示规则

- ≤ 8 人 → 全部展示
- \> 8 人 → 展示前 3 人 + et al. (N authors)

## 各模块不变量与细节

### fetch.py

- 统一输出 dict 格式见模块 docstring。所有源都必须产出完全一致的字段集合
- `_get_backoff` 是唯一的 HTTP 封装：指数退避共 7 次；arXiv 从 3s 开始，其它源从 1s 开始。尊重数字形式的 Retry-After；429/502/503 + RequestException 都重试
- **bioRxiv API 每页返回 30 条（不是 100）**。分页终止条件必须是 `if not coll: break`，不能写成 `len(coll) < 100`
- PubMed XML 解析 —— **严禁 `.//` 取 PMID/DOI**：`ReferenceList` 下的参考文献有相同结构的 PMID/DOI 节点。所有 XPath 必须以文章结点的直接子结点为锚（`./PubmedData/ArticleIdList/ArticleId` 而非 `.//ArticleId`）
- PubMed 标题可能有内嵌 `<i>/<sup>` 等标签，必须用 `itertext()` 取全文
- `fetch_all` 的 `backfill` 参数只在 `--date` 回填时为 True —— 这是给 arXiv/bioRxiv 额外天数的原因（索引延迟缓冲）

- 三源都必须完整翻页，不能用 max_results 作为总量截断。任何分页/明细请求失败都交给 fetch_all 记录 errors，不将部分数据当成完整结果。
- PubMed：page_size 控制 ESearch 每页 PMID 数，按 retstart 翻页，再每 100 个 PMID 取明细并检查 ID 完整性。超过 ESearch 的 10000 条硬限制时按日期拆分；单日仍超限则明确报错，不能声称抓取完成。
- bioRxiv：按原始 collection 长度推进 cursor（包括不符合类别的记录），直至空页，并检查已知 total；无总数截断。
- arXiv 使用 HTTPS、submittedDate 窗口、200 条分页，逐页取完 totalResults；翻页间隔至少 3 秒。超过 API 分页范围时明确报错并保留补抓起点。

### rank.py

- `_rank` dict 的键由 `_normalize_rank` 或 `_placeholder_rank` 构造，键恒齐全（`relevance_score`, `priority`, `why_relevant`, `novelty_for_me`, `worth_reading`），`priority` 恒大写。所有消费方可以安全地用 `p["_rank"]["priority"]` 而非 `.get(…, default)`
- 关键词粗筛时 `if t and t in text` —— 不能去掉 `if t`，因为 `"" in text` 恒为 True，config 里混入空串会让所有论文全局加分
- LLM 批次按 index 对齐：LLM 可能少返或乱序，`rank_by_idx.get(i)` 兜底为 `_placeholder_rank`
- 粗筛阈值为 0.2（0–1 分）。`select_top` 要求 `score >= min_score` 且优先级在 `accept_priorities` 中；默认分数线为 6/10（相当于 0.6），任何优先级都不能绕过分数线，EXCLUDE 始终排除。

### llm.py

- `LLMClient(enabled=True/False)`：三个环境变量缺一不可。`enabled=False` 时所有方法静默返回空/None
- `chat_json` → `_chat` → `parse_json_defensive`：解析链先去掉 markdown fence，再尝试 `json.loads`，失败后匹配第一个 `[ ]` 或 `{ }` 子串
- LLM 重试：429 + 5xx → 指数退避（2^attempt 秒，3 次）；4xx 其它 → 不重试，直接抛

### notify.py

- `build_report_md` 生成逐篇日报，不添加顶部总览。每篇保留英文摘要，统计在末尾。`render_report_html` 将日报使用的 Markdown 子集安全转换为白底单列 HTML，加粗和链接必须真正渲染，原始 HTML 必须转义。
- JSON 归档保留 abstract，旧归档可能没有；不能把缺失摘要伪装成已核验内容。
- 中文笔记仅基于标题及完整摘要，明确区分论文证据、研究建议和迁移边界；资源链接只提取摘要中的显式 URL。
- `send_empty_notice` 始终归档空日报 Markdown/JSON；`no_push=True` 时不发送，否则发 Email。
- SMTP 端口解析：`int(os.environ.get("SMTP_PORT") or 465)`。必须用 `or` 而不是 get 的默认值，因为 GitHub Secrets 设为空字符串时 `get("SMTP_PORT", "465")` 返回 `""` 而非 `"465"`

### main.py

三种运行模式，互斥：

1. `--date 2026-09-03` 回填：只取目标日期的论文，各源加缓冲区（arxiv+2d, biorxiv+5d），只写入 state 该日
2. `--end-date 2026-09-07` 锚定：PubMed / bioRxiv 窗口 `[D-3 0:00, D 0:00)`，arXiv 默认 `[D-3, D)` 并支持故障补抓。日报记 D，state 记 D。定时触发专用
3. 默认：自然窗口（配置的 lookback_days 天，以当前时刻为终点）

`--test-notify` 独立：默认读最新一份 report JSON/MD，可用 `--date` 指定归档日期，只发 Email，不抓取不调 LLM。Actions 的 `report_dates` 输入支持逗号分隔的日期列表；dry_run 时不发送。

| 路径 | 是否会落 seen 标记 | 是否会推送 |
|---|---|---|
| 正常有论文 | ✓（推送前） | ✓ |
| 0 候选 | 不写 | 空日 Email |
| 0 选中 | ✓（邮件前保存 state） | 空日 Email |
| 全部 LLM 评分失败 | 不写，返回失败 | 不推 |
| 无抓取结果 | 不写 | 带原因的空日 Email |
| `--no-notify` | ✓ | 不推 |
| `--dry-run` | 不写 | 不推 |
| `--test-notify` | 不写 | ✓ |

## 环境配置

### Windows / Linux 本地运行

- 使用各自系统的 `paper_scout` Conda 环境，Python 3.13，与 GitHub Actions 一致；不要使用 base 环境运行项目。
- 在项目根目录执行 `conda run --no-capture-output -n paper_scout python -X utf8 main.py --help`。`-X utf8` 兼容 Linux，也避免 Windows 重定向输出时的编码问题。
- 依赖统一使用 `requirements.txt`，本地配置统一使用 `.env`；Windows 和 WSL 的 Conda 环境不共用。首次配置和两种 shell 的启动命令见 README。

### 必需环境变量

```bash
OPENAI_BASE_URL   # OpenAI 兼容 endpoint
OPENAI_API_KEY    # API key
OPENAI_MODEL      # 模型名（如 gpt-6.2-sol）
```

### 可选

```bash
SMTP_HOST/PORT/USER/PASSWORD  # SMTP 配置，不配则跳过 Email 推送
EMAIL_TO          # 收件邮箱
NCBI_API_KEY      # PubMed 提速（10 req/s → 标准 3 req/s）
```

### 本地 .env

`main.py` 启动时自动调用 `dotenv.load_dotenv()`（如果装了 `python-dotenv`）。本地可以建 `.env` 文件放以上变量，不用 export。

### Git 代理（Clash Verge）

WSL 下 Clash Verge tun mode + 7897 HTTP/SOCKS 端口。TUN 负责直连，但 SSH 不走 TUN。

**HTTPS git 操作**（Claude/其它工具）：
```bash
git config --global http.proxy http://127.0.0.1:7897
git config --global https.proxy http://127.0.0.1:7897
```

**SSH git push**（人类终端）：
在 `~/.ssh/config` 追加：
```
Host github.com
    Hostname github.com
    ProxyCommand nc -X connect -x 127.0.0.1:7897 %h %p
```
这个规则只对 `git@github.com` 生效，不干扰你的其他 SSH 配置。

### GitHub Actions Secrets

Actions 在 daily.yml 设置模型及地址，通过 OPENAI_PLATFORM_API_KEY 注入 OPENAI_API_KEY。旧百度 Secrets 不再使用。注意：
- 值为空的 secret → `os.environ.get("K", "default")` 返回 `""` 而非 `"default"`
- 不用的 secret 直接删除，别留空值（或者代码侧用 `os.environ.get("K") or default`）
- Workflow 文件（`.github/workflows/daily.yml`）的修改需要 OAuth `workflow` 权限 —— `gh auth token` 默认可能不带这个 scope，此时需要用 SSH push workflow 变更

### GitHub Actions cron 延迟

`cron: 0 22 * * *` 对应北京时间 06:00。Actions 可能延迟数小时。日报日期用北京时间，查询边界仍按 UTC 计算。准点执行时距离 UTC 零点还有两小时，这段时间的新记录可在次日重叠窗口中检索。

## Gotchas（踩过的坑）

1. **bioRxiv 页大小** — API 每页返回 30 篇，不是 100。终止条件不能依赖 `len(coll) < 100`，只能判 `not coll`
2. **arXiv DOI 覆盖率 ~1%** — 不能指望用 DOI 给 arXiv 论文去重，必须依赖 `arxiv_id` 别名键
3. **PubMed XML 参考文献串号** — `ReferenceList` 里的参考文献节点也有 PMID/DOI。XPath 全部限定到文章结点根下
4. **空字符串 Secrets** — `os.environ.get("KEY", "fallback")` 的 fallback 只在 KEY **不存在** 时生效。Secrets 设了空值 → 返回 `""` → `int("")` 直接崩。用 `os.environ.get("KEY") or fallback`
5. **State 必须先落盘再推送** — 推送阶段的任何崩溃都不能丢 seen 记录，否则隔天重复推荐
6. **SMTP 接受 ≠ 收件箱送达** — `send_email` 成功只说明 SMTP 服务接受了邮件，最终投递仍受邮件服务商影响。
7. **Workflow 不要 hardcode `--days`** — 只有手动触发且用户明确填了 days 才传 `--days`，否则 fallback 到 config.yaml 的 `fetch.lookback_days`
8. **本地 state.json 与远程差异** — Actions bot 每次跑完都会 commit state.json。本地 git pull 前本地的 state 是过期版本。在本地跑涉及 state 的操作之前务必 `git pull`

## 测试

离线回归测试使用标准库 unittest：

```text
conda run --no-capture-output -n paper_scout python -X utf8 -m unittest discover -s tests
```

其它核心不变量可在 Linux Bash 中用一次性 Python heredoc 验证：

```bash
python3 - <<'EOF'
import fetch, rank, notify, llm
assert fetch._clean("  a\n b ") == "a b"
assert llm.parse_json_defensive("junk {\"a\":1} tail") == {"a": 1}
assert rank._placeholder_rank({})["_failed"] is True
# ...
print("OK")
EOF
```
