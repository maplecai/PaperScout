"""共享 LLM 客户端封装 —— 纯 requests 实现，走 OpenAI 兼容接口。

通过 Chat Completions 进行评分与总结。
"""
from __future__ import annotations

import json
import os
import re
import time
import logging

import requests

log = logging.getLogger("paper-scout")

MAX_RETRIES = 3
BACKOFF_BASE = 2.0  # 秒，指数退避


class LLMClient:
    def __init__(self, config: dict | None = None):
        cfg = (config or {}).get("llm", {})
        self.base_url = os.environ.get(
            cfg.get("base_url_env", "OPENAI_BASE_URL"), ""
        ).rstrip("/")
        self.api_key = os.environ.get(cfg.get("api_key_env", "OPENAI_API_KEY"), "")
        self.model = os.environ.get(cfg.get("model_env", "OPENAI_MODEL"), "")
        self.input_tokens = self.cached_tokens = self.output_tokens = 0
        self.attempts = self.metered = 0
        self.enabled = bool(self.base_url and self.api_key and self.model)
        if not self.enabled:
            log.warning(
                "LLM 未启用（缺少 OPENAI_BASE_URL / OPENAI_API_KEY / OPENAI_MODEL）。"
                "rank/summarize 将退化为占位输出。"
            )
            return
        self.session = requests.Session()
        log.info("LLM 启用: model=%s base_url=%s", self.model, self.base_url)

    def usage_summary(self) -> str:
        if not self.metered:
            return "本次 API 用量未返回，费用未知。"
        text = (f"{self.model} 输入 {self.input_tokens:,} token（含缓存 {self.cached_tokens:,}），"
                f"输出 {self.output_tokens:,} token")
        if self.model == "gpt-6.2-sol" and self.base_url == "https://api.openai.com/v1":
            # Standard short context, USD per million tokens, before credits.
            cost = ((self.input_tokens - self.cached_tokens) * 2
                    + self.cached_tokens * 0.10 + self.output_tokens * 10) / 1_000_000
            text += f"，按标准短上下文价格估算 ${cost:.4f}（抵扣赠金前）"
        if self.metered < self.attempts:
            text += f"。仅统计返回用量的 {self.metered}/{self.attempts} 次请求"
        return text + "。"

    # ---- 底层调用（带重试）-------------------------------------------
    def _chat(self, system: str, user: str, temperature: float = 0.2) -> str:
        if not self.enabled:
            return ""
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }
        if self.model == "gpt-6.2-sol":
            payload["reasoning_effort"] = "low"
            payload["store"] = False
        else:
            payload["temperature"] = temperature
        last_err = None
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                self.attempts += 1
                r = self.session.post(url, headers=headers, json=payload, timeout=120)
                if r.status_code == 429 or r.status_code >= 500:
                    # 限流/服务端错误值得重试
                    raise requests.HTTPError(
                        f"HTTP {r.status_code}: {r.text[:200]}", response=r
                    )
                r.raise_for_status()
                data = r.json()
                if usage := data.get("usage"):
                    if isinstance(usage.get("prompt_tokens"), int) and isinstance(usage.get("completion_tokens"), int):
                        self.metered += 1
                        self.input_tokens += usage["prompt_tokens"]
                        self.cached_tokens += (usage.get("prompt_tokens_details") or {}).get("cached_tokens") or 0
                        self.output_tokens += usage["completion_tokens"]
                    log.info("LLM tokens: input=%s output=%s",
                             usage.get("prompt_tokens"), usage.get("completion_tokens"))
                return data["choices"][0]["message"]["content"] or ""
            except requests.HTTPError as e:
                # 4xx（除 429）是请求本身的问题，重试无意义
                code = getattr(e.response, "status_code", None)
                if code and 400 <= code < 500 and code != 429:
                    log.error("LLM 请求错误（不重试）: %s", e)
                    raise
                last_err = e
            except Exception as e:
                last_err = e
            if attempt < MAX_RETRIES:
                wait = BACKOFF_BASE ** attempt
                log.warning(
                    "LLM 调用失败 (第 %d/%d 次)，%.0fs 后重试: %s",
                    attempt, MAX_RETRIES, wait, str(last_err)[:150],
                )
                time.sleep(wait)
        log.error("LLM 调用最终失败（已重试 %d 次）: %s", MAX_RETRIES, last_err)
        raise last_err

    # ---- 结构化 JSON 输出 -------------------------------------------
    def chat_json(self, system: str, user: str, temperature: float = 0.2) -> object:
        """让 LLM 返回 JSON。防御性解析：去 markdown fence，提取第一个 JSON 对象/数组。"""
        raw = self._chat(system, user, temperature)
        return parse_json_defensive(raw)


def parse_json_defensive(raw: str):
    """从 LLM 输出里抠出 JSON。支持带 ```json fence、前后有解释文字的情况。"""
    if not raw:
        return None
    s = raw.strip()
    # 去 markdown code fence
    s = re.sub(r"^```(?:json)?\s*", "", s)
    s = re.sub(r"\s*```$", "", s)
    s = s.strip()
    # 先尝试整体解析
    try:
        return json.loads(s)
    except Exception:
        pass
    # 退化：截取第一个 { ... } 或 [ ... ]
    for opener, closer in [("[", "]"), ("{", "}")]:
        start = s.find(opener)
        end = s.rfind(closer)
        if start != -1 and end != -1 and end > start:
            try:
                return json.loads(s[start : end + 1])
            except Exception:
                continue
    log.error("LLM JSON 解析失败，原始输出前 500 字: %s", raw[:500])
    return None
