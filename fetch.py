"""论文抓取模块。

三个数据源各自独立，单个失败不影响其它。统一输出 Paper dict：
{
  "id": "pubmed:12345678",          # 去重主键 source:raw_id
  "source": "pubmed|arxiv|biorxiv",
  "raw_id": "12345678",
  "title": str,
  "abstract": str,
  "authors": [str],
  "date": "YYYY-MM-DD",
  "url": str,
  "doi": str | "",
  "pmid": str | "",
  "arxiv_id": str | "",
}
"""
from __future__ import annotations

import logging
import os
import re
import time
from datetime import datetime, timedelta

import requests

log = logging.getLogger("paper-scout")

PUBMED_BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
ARXIV_BASE = "https://export.arxiv.org/api/query"
BIORXIV_BASE = "https://api.biorxiv.org/details/biorxiv"

# 检索词构造时剔除的泛词 —— 命中率太高，会淹没具体领域词
_BROAD_TERMS = {"machine learning", "computational genomics",
                "representation learning for biological sequences"}


def _build_search_terms(profile: dict) -> list[str]:
    """从 research_interests + active_projects.keywords 合并、去重、去泛词。"""
    terms = list(profile.get("research_interests", []))
    for proj in profile.get("active_projects", []):
        terms.extend(proj.get("keywords", []))
    # 去重保序
    seen = set()
    out = []
    for t in terms:
        if t.lower() not in _BROAD_TERMS and t not in seen:
            seen.add(t)
            out.append(t)
    return out


def _date_range(days: int, end_date: str | None = None) -> tuple[str, str]:
    if end_date:
        today = datetime.strptime(end_date, "%Y-%m-%d").date()
    else:
        today = datetime.utcnow().date()
    start = today - timedelta(days=days)
    return start.strftime("%Y-%m-%d"), today.strftime("%Y-%m-%d")


def _get_backoff(url: str, *, params: dict | None = None, tries: int = 7, label: str = ""):
    """指数退避 GET：1s 起、每次翻倍封顶 64s。429/5xx/网络错误都重试，最后一次仍失败则抛异常。"""
    name = label or url
    delay = 3 if url == ARXIV_BASE else 1
    last_err: Exception | None = None
    for i in range(tries):
        if i:
            log.warning("%s 重试 %d/%d (等 %ds)", name, i, tries - 1, delay)
            time.sleep(delay)
            delay = min(delay * 2, 64)
        try:
            r = requests.get(url, params=params, timeout=60)
            if r.status_code in (429, 502, 503) and i < tries - 1:
                last_err = requests.HTTPError(f"HTTP {r.status_code}")
                log.warning("%s HTTP %d", name, r.status_code)
                retry_after = r.headers.get("Retry-After", "")
                if retry_after.isdigit():
                    delay = max(delay, int(retry_after))
                continue
            r.raise_for_status()
            return r
        except requests.RequestException as e:
            last_err = e
    raise last_err  # type: ignore[misc]


# ====================================================================
# PubMed (NCBI E-utilities)
# ====================================================================
def fetch_pubmed(cfg: dict, days: int, end_date: str | None = None) -> list[dict]:
    src_cfg = cfg.get("sources", {}).get("pubmed", {})
    if not src_cfg.get("enabled", True):
        return []
    api_key = os.environ.get("NCBI_API_KEY", "")
    start, end = _date_range(days, end_date)

    # 构造查询：用户 query > search_terms > 自动从 active_projects.keywords + research_interests 构造
    # 注意：不要把 "machine learning" / "computational genomics" 这种泛词当搜索词，
    # 否则 PubMed 会返回海量无关临床 ML 论文。只用基因组学专用词。
    query = src_cfg.get("query", "").strip()
    if not query:
        terms = _build_search_terms(cfg.get("_profile", {}))
        topic_q = " OR ".join(f'"{t}"' for t in terms) if terms else '"enhancer" OR "epigenetic"'
        query = f'({topic_q}) AND ("{start}"[PDAT] : "{end}"[PDAT])'
    else:
        query = f'({query}) AND ("{start}"[PDAT] : "{end}"[PDAT])'

    page_size = int(src_cfg.get("page_size", 1000))
    if not 1 <= page_size <= 10000:
        raise ValueError("PubMed page_size 必须在 1–10000 之间")
    # ESearch 最多返回 10000 个 PubMed ID；大窗口按日期拆分，避免静默截断。
    date_windows = [(start, end)]
    ids = []
    while date_windows:
        lo, hi = date_windows.pop()
        window_query = query if (lo, hi) == (start, end) else f'({query}) AND ("{lo}"[PDAT] : "{hi}"[PDAT])'
        params = {
            "db": "pubmed", "term": window_query, "retstart": 0,
            "retmax": page_size, "sort": "date", "datetype": "pdat", "retmode": "json",
        }
        if api_key:
            params["api_key"] = api_key
        window_ids = []
        while True:
            params["retmax"] = min(page_size, 10000 - params["retstart"])
            r = _get_backoff(f"{PUBMED_BASE}/esearch.fcgi", params=params, label="PubMed esearch")
            res = r.json()["esearchresult"]
            total = int(res["count"])
            if total > 10000:
                if lo == hi:
                    raise ValueError(f"PubMed {lo} 单日超过 10000 条，需要细分检索条件；本次未完整抓取")
                first, last = datetime.fromisoformat(lo), datetime.fromisoformat(hi)
                mid = first + (last - first) // 2
                date_windows.extend([(lo, mid.strftime("%Y-%m-%d")),
                                     ((mid + timedelta(days=1)).strftime("%Y-%m-%d"), hi)])
                time.sleep(0.35)
                break
            page_ids = res["idlist"]
            if not page_ids and params["retstart"] < total:
                raise ValueError("PubMed 返回空页但 PMID 尚未取完")
            window_ids.extend(page_ids)
            params["retstart"] += len(page_ids)
            time.sleep(0.35)
            if params["retstart"] >= total:
                if len(set(window_ids)) != total:
                    raise ValueError("PubMed 分页 PMID 数与 count 不一致，请重试")
                ids.extend(window_ids)
                break
    ids = list(dict.fromkeys(ids))
    log.info("PubMed: %d hits, efetch...", len(ids))

    papers = []
    for i in range(0, len(ids), 100):
        batch = ids[i:i + 100]
        r = _get_backoff(
            f"{PUBMED_BASE}/efetch.fcgi",
            params={"db": "pubmed", "id": ",".join(batch), "rettype": "abstract", "retmode": "xml",
                    **({"api_key": api_key} if api_key else {})},
            label="PubMed efetch",
        )
        parsed = _parse_pubmed_xml(r.text)
        if {p["pmid"] for p in parsed} != set(batch):
            raise ValueError("PubMed efetch 返回或解析的 PMID 不完整")
        papers.extend(parsed)
        time.sleep(0.35)
    log.info("PubMed: 解析得 %d 篇", len(papers))
    return papers


def _parse_pubmed_xml(xml: str) -> list[dict]:
    import xml.etree.ElementTree as ET

    out = []
    try:
        root = ET.fromstring(xml)
    except Exception as e:
        log.error("PubMed XML 解析失败: %s", e)
        return out
    for art in root.findall(".//PubmedArticle"):
        try:
            # 全部路径都锚定到文章自身，不能用 .// —— 否则会抓到
            # ReferenceList / CommentsCorrections 里参考文献的 PMID/DOI/作者。
            cit = art.find("./MedlineCitation")
            article = cit.find("./Article") if cit is not None else None
            if article is None:
                continue
            pmid = _txt(cit, "./PMID")
            # ArticleTitle 内可能有 <i>/<sup> 等嵌套标签，必须用 itertext 取全文
            title_el = article.find("./ArticleTitle")
            title = "".join(title_el.itertext()) if title_el is not None else ""
            # journal
            journal_el = article.find("./Journal/Title")
            journal = ("".join(journal_el.itertext()) if journal_el is not None else "") or ""
            # abstract may have multiple AbstractText sections
            abs_parts = []
            for at in article.findall("./Abstract/AbstractText"):
                label = at.get("Label")
                txt = "".join(at.itertext()).strip()
                if txt:
                    abs_parts.append(f"{label}: {txt}" if label else txt)
            abstract = "\n".join(abs_parts)
            authors = []
            # 通讯作者取最后一位作者（惯例）；其若在 XML 中没有 Affiliation，
            # 回退到前一位带单位的作者（覆盖式赋值，名字与单位保持配对）
            corr_author, corr_aff = "", ""
            for a in article.findall("./AuthorList/Author"):
                ln = _txt(a, "./LastName")
                fn = _txt(a, "./ForeName")
                if ln:
                    authors.append(f"{fn} {ln}".strip())
                aff = _txt(a, "./AffiliationInfo/Affiliation")
                if aff:
                    corr_author = f"{fn} {ln}".strip()
                    corr_aff = aff
            # date：优先 ArticleDate（电子发表日），PubDate 是期刊卷期日期可能超前数月
            adate = article.find("./ArticleDate")
            if adate is not None:
                y = _txt(adate, "./Year")
                m = _txt(adate, "./Month") or "01"
                d = _txt(adate, "./Day") or "01"
            else:
                pd = article.find("./Journal/JournalIssue/PubDate")
                y = _txt(pd, "./Year") if pd is not None else ""
                m = (_txt(pd, "./Month") if pd is not None else "") or "01"
                d = (_txt(pd, "./Day") if pd is not None else "") or "01"
            m_num = _month_to_num(m)
            try:
                d_num = int(d)
            except ValueError:
                d_num = 1
            date = f"{y}-{m_num:02d}-{d_num:02d}" if y else datetime.utcnow().strftime("%Y-%m-%d")
            # DOI：必须限定在文章自身的 ArticleIdList / ELocationID 里。
            # 用 .//ArticleId 会把 ReferenceList 里参考文献的 DOI 也抓进来（严重串号 bug）。
            doi = ""
            for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
                if aid.get("IdType") == "doi":
                    doi = (aid.text or "").strip()
                    break
            if not doi:
                for eid in article.findall("./ELocationID"):
                    if eid.get("EIdType") == "doi":
                        doi = (eid.text or "").strip()
                        break
            out.append({
                "id": f"pubmed:{pmid}", "source": "pubmed", "raw_id": pmid,
                "title": _clean(title), "abstract": _clean(abstract),
                "journal": journal,
                "authors": authors, "date": date,
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else "",
                "doi": doi.lower(), "pmid": pmid, "arxiv_id": "",
                "corr_author": corr_author, "corr_affiliation": corr_aff,
            })
        except Exception as e:
            log.warning("PubMed 单篇解析失败: %s", e)
    return out


# ====================================================================
# arXiv
# ====================================================================
def arxiv_window(cfg: dict, days: int, end_date: str | None = None) -> tuple[datetime, datetime]:
    end = datetime.strptime(end_date, "%Y-%m-%d") if end_date else datetime.utcnow()
    cutoff = end - timedelta(days=days)
    upper = end + timedelta(days=1) if end_date else end
    if cfg.get("_arxiv_retry_from"):
        cutoff = min(cutoff, datetime.fromisoformat(cfg["_arxiv_retry_from"]))
    return cutoff, upper


def fetch_arxiv(cfg: dict, days: int, end_date: str | None = None) -> list[dict]:
    import xml.etree.ElementTree as ET

    src_cfg = cfg.get("sources", {}).get("arxiv", {})
    if not src_cfg.get("enabled", True):
        return []
    prof = cfg.get("_profile", {})
    cats = src_cfg.get("categories", ["q-bio"])
    cat_q = " OR ".join(f"cat:{c}*" for c in cats)
    terms = _build_search_terms(prof)
    kw_q = " OR ".join(f'abs:"{k}"' for k in terms) if terms else ""
    query = f"({cat_q}) OR ({kw_q})" if kw_q else cat_q

    cutoff, upper = arxiv_window(cfg, days, end_date)
    query = f"({query}) AND submittedDate:[{cutoff:%Y%m%d%H%M} TO {upper:%Y%m%d%H%M}]"
    page_size = int(src_cfg.get("page_size", 200))
    if not 1 <= page_size <= 2000:
        raise ValueError("arXiv page_size 必须在 1–2000 之间")
    params = {
        "search_query": query, "start": 0, "max_results": page_size,
        "sortBy": "submittedDate", "sortOrder": "ascending",
    }
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom",
          "os": "http://a9.com/-/spec/opensearch/1.1/"}
    out = []
    log.info("arXiv 窗口 [%s, %s)", cutoff.isoformat(), upper.isoformat())
    while True:
        r = _get_backoff(ARXIV_BASE, params=params, label="arXiv")
        root = ET.fromstring(r.text)
        total = int(root.findtext("os:totalResults", namespaces=ns))
        entries = root.findall("a:entry", ns)
        if not entries and params["start"] < total:
            raise ValueError("arXiv 返回空页但尚未取完全部结果")
        for e in entries:
            try:
                raw_id = e.find("a:id", ns).text.strip().rsplit("/", 1)[-1]
                # strip version v1
                base_id = re.sub(r"v\d+$", "", raw_id)
                title = e.find("a:title", ns).text.strip()
                summary = e.find("a:summary", ns).text.strip()
                published = e.find("a:published", ns).text.strip()
                dt = datetime.fromisoformat(published.replace("Z", "+00:00")).replace(tzinfo=None)
                if dt < cutoff or dt >= upper:
                    continue
                authors = [a.find("a:name", ns).text for a in e.findall("a:author", ns) if a.find("a:name", ns) is not None]
                # 与 PubMed 一样保留最后一位带机构的作者；不推断通讯身份。
                corr_author, corr_aff = "", ""
                for author in e.findall("a:author", ns):
                    affiliations = [_clean(a.text or "") for a in author.findall("arxiv:affiliation", ns)]
                    affiliation = "; ".join(a for a in affiliations if a)
                    if affiliation:
                        corr_author = _clean(author.findtext("a:name", default="", namespaces=ns))
                        corr_aff = affiliation
                # DOI link
                doi = ""
                for link in e.findall("a:link", ns):
                    if link.get("title") == "doi":
                        doi = link.get("href", "").replace("http://dx.doi.org/", "").lower()
                out.append({
                    "id": f"arxiv:{base_id}", "source": "arxiv", "raw_id": base_id,
                    "title": _clean(title), "abstract": _clean(summary),
                    "journal": "arXiv",
                    "authors": authors, "date": published[:10],
                    "url": f"https://arxiv.org/abs/{base_id}",
                    "doi": doi, "pmid": "", "arxiv_id": base_id,
                    "corr_author": corr_author, "corr_affiliation": corr_aff,
                })
            except Exception as ex:
                raise ValueError(f"arXiv 单篇解析失败: {ex}") from ex
        params["start"] += len(entries)
        if params["start"] >= total:
            break
        if params["start"] >= 30000:
            raise ValueError("arXiv 结果超过 API 分页范围，请缩小补抓窗口")
        time.sleep(3)
    log.info("arXiv: %d 篇 (窗口内)", len(out))
    return out


# ====================================================================
# bioRxiv
# ====================================================================
def fetch_biorxiv(cfg: dict, days: int, end_date: str | None = None) -> list[dict]:
    src_cfg = cfg.get("sources", {}).get("biorxiv", {})
    if not src_cfg.get("enabled", True):
        return []
    wanted_cats = [c.lower() for c in src_cfg.get("categories", [])]
    start, end = _date_range(days, end_date)
    out = []
    cursor = 0
    total = 0
    while True:
        url = f"{BIORXIV_BASE}/{start}/{end}/{cursor}"
        r = _get_backoff(url, label=f"bioRxiv cursor={cursor}")
        data = r.json()
        for message in data.get("messages", []):
            if "cursor" in message and int(message["cursor"]) != cursor:
                raise ValueError("bioRxiv 返回的 cursor 与请求不一致")
            if "total" in message:
                total = int(message["total"])
        coll = data["collection"]
        if not coll:
            if cursor < total:
                raise ValueError("bioRxiv 返回空页但尚未取完全部结果")
            break
        for item in coll:
            if wanted_cats and (item.get("category") or "").lower() not in wanted_cats:
                continue
            doi = (item.get("doi") or "").lower()
            title = item.get("title", "")
            abstract = item.get("abstract", "")
            authors_str = item.get("authors", "")
            authors = [a.strip() for a in authors_str.split(";") if a.strip()] if authors_str else []
            date = (item.get("date") or "")[:10]
            corr_author = item.get("author_corresponding", "") or ""
            corr_aff = item.get("author_corresponding_institution", "") or ""
            out.append({
                "id": f"biorxiv:{doi}", "source": "biorxiv", "raw_id": doi,
                "title": _clean(title), "abstract": _clean(abstract),
                "journal": "bioRxiv",
                "authors": authors, "date": date,
                "url": f"https://www.biorxiv.org/content/{doi}v1" if doi else "",
                "doi": doi, "pmid": "", "arxiv_id": "",
                "corr_author": corr_author, "corr_affiliation": corr_aff,
            })
        cursor += len(coll)
        time.sleep(0.3)
    log.info("bioRxiv: %d 篇", len(out))
    return out


# ====================================================================
# 汇总 + 去重
# ====================================================================
def fetch_all(cfg: dict, days: int, end_date: str | None = None, backfill: bool = False) -> tuple[list[dict], list[str]]:
    """调用所有启用的数据源。单源失败返回空列表，不影响其它。返回 (papers, errors)。

    backfill (--date 回填) 时各源使用不同的回溯天数以应对索引延迟：
    PubMed 索引快(小时级)，arXiv/bioRxiv 有数天延迟。"""
    errors = []
    all_papers = []
    # 回填时各源的回溯天数：PubMed 不需要额外缓冲，arXiv/bioRxiv 需要
    src_days_extra = {"pubmed": 0, "arxiv": 2, "biorxiv": 5}

    for name, fn in [("pubmed", fetch_pubmed), ("arxiv", fetch_arxiv), ("biorxiv", fetch_biorxiv)]:
        try:
            d = days + (src_days_extra.get(name, 0) if backfill else 0)
            papers = fn(cfg, d, end_date)
            all_papers.extend(papers)
        except Exception as e:
            log.error("数据源 %s 整体异常: %s", name, e)
            errors.append(f"{name}: {e}")

    # 跨源去重：优先级 pubmed > arxiv > biorxiv；按 DOI 合并
    seen_ids = set()
    seen_doi = {}
    deduped = []
    # 按 source 优先级排序
    pri = {"pubmed": 0, "arxiv": 1, "biorxiv": 2}
    all_papers.sort(key=lambda p: pri.get(p["source"], 9))
    for p in all_papers:
        if p["id"] in seen_ids:
            continue
        doi = p.get("doi", "")
        if doi and doi in seen_doi:
            # 合并 cross id 到已存在的那篇
            keep = seen_doi[doi]
            if not keep.get("pmid") and p.get("pmid"):
                keep["pmid"] = p["pmid"]
            if not keep.get("arxiv_id") and p.get("arxiv_id"):
                keep["arxiv_id"] = p["arxiv_id"]
            continue
        seen_ids.add(p["id"])
        if doi:
            seen_doi[doi] = p
        deduped.append(p)
    log.info("去重后候选总数: %d (来自 %d)", len(deduped), len(all_papers))
    return deduped, errors


# ---- 小工具 --------------------------------------------------------
_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun",
     "jul", "aug", "sep", "oct", "nov", "dec"], start=1)}


def _month_to_num(m: str) -> int:
    """PubMed 月份可能是 '09' / '9' / 'Sep' / 'September'。"""
    m = (m or "").strip()
    if not m:
        return 1
    if m.isdigit():
        n = int(m)
        return n if 1 <= n <= 12 else 1
    return _MONTHS.get(m[:3].lower(), 1)


def _txt(node, path):
    el = node.find(path)
    return (el.text or "").strip() if el is not None and el.text else ""


def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip() if s else ""
